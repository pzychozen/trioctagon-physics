"""Read-only verification of an extracted MONSTER_RESEARCH recovery.

Run: python -B verify_recovery.py [MONSTER_RESEARCH] [original-source-folder]
No research code is imported or executed. Stdlib only.
"""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import unquote


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = []

    def require(condition, detail):
        if not condition:
            errors.append(detail)

    manifest_bytes = (root / 'MANIFEST.sha256').read_bytes()
    ledger = {}
    for line in manifest_bytes.decode('utf-8').splitlines():
        expected, name = line.split('  ', 1)
        require(name not in ledger, 'Duplicate recovery manifest path: ' + name)
        ledger[name] = expected
        path = root / name
        require(path.is_file() and digest(path.read_bytes()) == expected, 'Recovery hash: ' + name)
    actual_paths = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    require(actual_paths == set(ledger) | {'MANIFEST.sha256'}, 'Recovery manifest path coverage')
    inventory = json.loads((root / 'provenance/PAYLOAD_INVENTORY.json').read_text(encoding='utf-8'))
    for row in inventory:
        data = (root / row['path']).read_bytes()
        require(len(data) == row['bytes'] and digest(data) == row['sha256'], 'Payload inventory: ' + row['path'])
    archives = json.loads((root / 'provenance/ARCHIVE_INVENTORY.json').read_text(encoding='utf-8'))
    snapshots = {}
    checksums = 0
    manifest_instances = 0
    for archive in archives:
        p = root / archive['preserved_path']
        with zipfile.ZipFile(p) as z:
            require(z.testzip() is None, 'ZIP CRC: ' + p.name)
            infos = z.infolist()
            require([i.filename for i in infos] == [r['path'] for r in archive['entries']], 'Archive entry order: ' + p.name)
            require(z.comment.hex() == archive['comment_hex'], 'Archive comment: ' + p.name)
            members = {}
            for info, record in zip(infos, archive['entries']):
                data = z.read(info)
                require(digest(data) == record['sha256'] and len(data) == record['bytes'], 'Archive member: ' + info.filename)
                if not info.is_dir():
                    members[info.filename] = data
                    require((root / archive['extraction'] / info.filename).read_bytes() == data, 'Extracted bytes: ' + info.filename)
            snapshots[archive['source']] = members
            for name, data in members.items():
                if not Path(name).name.startswith('SHA256SUMS'):
                    continue
                manifest_instances += 1
                targets = set()
                for line in data.decode('utf-8').splitlines():
                    if not line.strip():
                        continue
                    m = re.fullmatch(r'([0-9a-fA-F]{64}) [ *](.+)', line)
                    require(m is not None, 'Malformed historical checksum line')
                    if m is None:
                        continue
                    expected, target = m.groups()
                    require(target not in targets, 'Duplicate historical checksum target')
                    targets.add(target)
                    checksums += 1
                    require(target in members and digest(members[target]) == expected.lower(), 'Historical checksum: ' + p.name + ':' + target)
                cp = re.fullmatch(r'monster_research_checkpoint_(\d+)\.zip', p.name)
                own = name == 'SHA256SUMS_HANDOFF.txt' or (cp and name == f'SHA256SUMS_checkpoint_{cp[1]}.txt')
                if own:
                    require(targets == set(members) - {name}, 'Own manifest coverage: ' + p.name)

    final = snapshots['monster_research_checkpoint_17.zip']
    historical_members = 0
    for name, members in snapshots.items():
        if name.startswith('monster_research_checkpoint_'):
            for n, b in members.items():
                require(final.get(n) == b, 'Historical mismatch: ' + name + ':' + n)
                historical_members += name != 'monster_research_checkpoint_17.zip'
    spec = json.loads((root / 'publication_handoff/INPUT_MANIFEST.json').read_text(encoding='utf-8'))
    for name, row in spec['archives'].items():
        require(digest((root / 'original_archives' / name).read_bytes()) == row['sha256'], 'Input archive hash: ' + name)
        require(len(snapshots[name]) == row['entries'], 'Input archive count: ' + name)
    require(set(final) == {r['name'] for r in spec['cp17_members']}, 'Input CP17 path set')
    for row in spec['cp17_members']:
        b = final[row['name']]
        require(len(b) == row['bytes'] and digest(b) == row['sha256'], 'Input CP17 identity: ' + row['name'])
        if row['introduced_checkpoint'] == 1:
            require((root / 'originals' / row['name']).read_bytes() == b, 'CP01 original identity')
    for row in spec['origin_sketches']:
        b = (root / 'publication_handoff' / row['name']).read_bytes()
        require(len(b) == row['bytes'] and digest(b) == row['sha256'], 'Sketch identity: ' + row['name'])
    original_checks = 0
    if len(sys.argv) > 2:
        original = Path(sys.argv[2]).resolve()
        source = json.loads((root / 'provenance/SOURCE_INVENTORY.json').read_text(encoding='utf-8'))
        require({p.relative_to(original).as_posix() for p in original.rglob('*') if p.is_file()} == {r['source'] for r in source['files']}, 'Source file coverage')
        for row in source['files']:
            original_checks += 1
            require((original / row['source']).read_bytes() == (root / row['path']).read_bytes(), 'Original source byte identity: ' + row['source'])
    supplemental_checks = 0
    supplement_path = root / 'provenance/SUPPLEMENTAL_PROVENANCE.json'
    if supplement_path.is_file():
        supplement = json.loads(supplement_path.read_text(encoding='utf-8'))
        for row in supplement['files']:
            data = (root / row['path']).read_bytes()
            require(len(data) == row['bytes'] and digest(data) == row['sha256'], 'Supplemental provenance identity')
            if len(sys.argv) > 2:
                supplied = Path(row['source'])
                require(supplied.is_file() and supplied.read_bytes() == data, 'Supplemental original attachment identity')
            supplemental_checks += 1
    # New navigation only. Original research/handoff links are historical evidence.
    link_checks = 0
    for name in ['README.md', 'RECOVERY_REPORT.md', 'publication_handoff/origin_sketches/PROVENANCE_NOTICE.md']:
        if not (root / name).is_file():
            continue
        content = (root / name).read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)', content):
            if '://' not in target and not target.startswith('#'):
                link_checks += 1
                require(((root / name).parent / unquote(target.split('#')[0])).exists(), 'Navigation link: ' + target)
    report = dict(status='PASS' if not errors else 'FAIL', scope='Archival integrity only',
                  files=len(actual_paths), total_bytes=sum((root / n).stat().st_size for n in actual_paths),
                  manifest_entries=len(ledger), manifest_sha256=digest(manifest_bytes),
                  payload_files=len(inventory), archives=len(archives), manifest_instances=manifest_instances,
                  historical_checksum_assertions=checksums, historical_members_compared=historical_members,
                  original_source_comparisons=original_checks, supplemental_original_comparisons=supplemental_checks,
                  navigation_links_checked=link_checks, errors=errors)
    print(json.dumps(report, indent=2))
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
