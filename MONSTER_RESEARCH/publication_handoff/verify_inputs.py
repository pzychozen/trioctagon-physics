"""Read-only byte verification for the Monster publication handoff.

Run with Python 3: python -B -X utf8 verify_inputs.py <directory of saved ZIPs>
No scientific code is imported or executed, and no files are written.
Exit 0 = no detected integrity mismatch (optional copies may be absent).
Exit 1 = missing canonical archive or integrity mismatch.
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with path.open('rb') as handle:
        digest = hashlib.sha256()
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            digest.update(chunk)
        return digest.hexdigest()


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    base = Path(__file__).resolve().parent
    root = Path(sys.argv[1]).expanduser().resolve()
    manifest = json.loads((base / 'INPUT_MANIFEST.json').read_text(encoding='utf-8'))
    expected = {row['name']: row for row in manifest['cp17_members']}
    canonical = 'monster_research_checkpoint_17.zip'
    errors, missing, checked_archives, loose, sketch_checks = [], [], [], [], []
    for name, spec in manifest['archives'].items():
        path = root / name
        if not path.is_file():
            if name == canonical:
                errors.append({'file': name, 'reason': 'missing canonical archive'})
            else:
                missing.append(name)
            continue
        try:
            actual = file_sha(path)
            if actual != spec['sha256']:
                errors.append({'file': name, 'reason': 'archive SHA-256 mismatch', 'actual': actual})
            with zipfile.ZipFile(path) as z:
                names = z.namelist()
                if len(names) != spec['entries'] or len(set(names)) != len(names):
                    errors.append({'file': name, 'reason': 'unexpected or duplicate entries'})
                bad = z.testzip()
                if bad is not None:
                    errors.append({'file': name, 'reason': 'ZIP integrity failure', 'entry': bad})
                members = {}
                for item in names:
                    data = z.read(item)
                    members[item] = sha(data)
                    if item not in expected or members[item] != expected[item]['sha256'] or len(data) != expected[item]['bytes']:
                        errors.append({'file': name, 'entry': item, 'reason': 'member differs from retained CP17 identity'})
                if name == canonical and set(members) != set(expected):
                    errors.append({'file': name, 'reason': 'canonical member set mismatch'})
                suffix = name[-6:-4]
                ledger_name = f'SHA256SUMS_checkpoint_{suffix}.txt'
                count = 0
                if ledger_name in members:
                    ledger = z.read(ledger_name).decode('utf-8').splitlines()
                    listed = set()
                    for line in ledger:
                        if not line.strip():
                            continue
                        digest, member = line.split(maxsplit=1)
                        member = member.lstrip('*')
                        if member in listed or members.get(member) != digest:
                            errors.append({'file': name, 'entry': member, 'reason': 'historical manifest mismatch or duplicate'})
                        listed.add(member)
                        count += 1
                    if listed != set(names) - {ledger_name}:
                        errors.append({'file': name, 'reason': 'historical manifest coverage mismatch'})
                elif suffix != '02':
                    errors.append({'file': name, 'reason': 'expected historical manifest missing'})
                checked_archives.append({'name': name, 'sha256': actual, 'members': len(names), 'historical_manifest_rows': count})
        except (OSError, zipfile.BadZipFile, ValueError, KeyError, RuntimeError) as exc:
            errors.append({'file': name, 'reason': str(exc)})
    missing_loose = []
    for name, spec in expected.items():
        path = root / name
        if not path.is_file():
            missing_loose.append(name)
            continue
        try:
            actual = file_sha(path)
            loose.append(name)
            if actual != spec['sha256'] or path.stat().st_size != spec['bytes']:
                errors.append({'file': name, 'reason': 'loose copy differs from canonical identity', 'actual': actual})
        except OSError as exc:
            errors.append({'file': name, 'reason': str(exc)})
    for spec in manifest['origin_sketches']:
        path = base / spec['name']
        try:
            actual = file_sha(path)
            if actual != spec['sha256'] or path.stat().st_size != spec['bytes']:
                errors.append({'file': spec['name'], 'reason': 'sketch SHA-256 or size mismatch'})
            sketch_checks.append({'file': spec['name'], 'sha256': actual})
        except OSError as exc:
            errors.append({'file': spec['name'], 'reason': str(exc)})
    report = {
        'status': 'FAIL' if errors else 'PASS_INPUT_INTEGRITY_ONLY',
        'source_directory': str(root),
        'archives_checked': checked_archives,
        'optional_older_archives_missing': missing,
        'loose_copies_checked': loose,
        'optional_loose_copies_missing': missing_loose,
        'sketches_checked': sketch_checks,
        'errors': errors,
        'scope': 'Byte identity only; no mathematical validation or scientific execution.'
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
