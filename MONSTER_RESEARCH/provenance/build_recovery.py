"""Archive byte-preserving Monster inputs and independently verify their ledgers.

No research programs are imported or executed. The supplied handoff verifier is
run only after its source has been reviewed; it checks bytes using stdlib only.
Usage: python -B build_recovery.py SOURCE EMPTY_DESTINATION BASE_COMMIT
"""
import collections
import hashlib
import json
import platform
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    source, dest = map(lambda s: Path(s).resolve(), sys.argv[1:3])
    baseline = sys.argv[3]
    if dest.exists():
        raise SystemExit('Destination must not exist; never overwrite a prior recovery.')
    dest.mkdir(parents=True)
    records, archive_records, checks = [], [], []
    snapshots = {}
    original_bytes = {}

    def write(name, data):
        p = dest / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        assert p.read_bytes() == data, name

    def text(name, content):
        write(name, content.encode('utf-8'))

    def js(name, content):
        text(name, json.dumps(content, indent=2, ensure_ascii=False) + '\n')

    source_paths = sorted(source.rglob('*'))
    assert not any(p.is_symlink() for p in source_paths), 'Review symbolic links separately'
    source_dirs = [p.relative_to(source).as_posix() for p in source_paths if p.is_dir()]
    for p in source_paths:
        if not p.is_file():
            continue
        rel = p.relative_to(source).as_posix()
        b = p.read_bytes()
        original_bytes[rel] = b
        is_archive = zipfile.is_zipfile(p)
        target = ('original_archives/' if is_archive else 'originals/') + rel
        write(target, b)
        records.append(dict(path=target, kind='original_file', source=rel,
                            bytes=len(b), sha256=sha(b), mtime_ns=p.stat().st_mtime_ns))
        if not is_archive:
            continue
        cp = re.fullmatch(r'monster_research_checkpoint_(\d+)\.zip', p.name)
        if cp:
            prefix = f'checkpoints/checkpoint_{int(cp[1]):02d}/'
        elif p.name == 'monster_publication_handoff.zip':
            prefix = 'publication_handoff/'
        else:
            prefix = 'extracted_other/' + rel + '/'
        with zipfile.ZipFile(p) as z:
            names = z.namelist()
            assert len(names) == len(set(names)), ('Duplicate archive names', rel)
            assert len(names) == len(set(n.casefold() for n in names)), ('Case collision', rel)
            assert z.testzip() is None, ('CRC error', rel)
            entries = []
            content = {}
            for ordinal, info in enumerate(z.infolist()):
                name = info.filename
                pp = PurePosixPath(name)
                assert not pp.is_absolute() and '..' not in pp.parts and '\\' not in name and ':' not in name
                assert ((info.external_attr >> 16) & 0o170000) != 0o120000, 'Archive symlink'
                b = z.read(info)
                entry = dict(ordinal=ordinal, path=name, directory=info.is_dir(),
                             bytes=len(b), compressed_bytes=info.compress_size,
                             sha256=sha(b), crc32=f'{info.CRC:08x}', date_time=list(info.date_time),
                             compression=info.compress_type, flags=info.flag_bits,
                             external_attr=info.external_attr, extra_hex=info.extra.hex(),
                             comment_hex=info.comment.hex())
                entries.append(entry)
                if info.is_dir():
                    (dest / prefix / name).mkdir(parents=True, exist_ok=True)
                else:
                    content[name] = b
                    write(prefix + name, b)
                    records.append(dict(path=prefix + name, kind='archive_member', source=rel,
                                        member=name, bytes=len(b), sha256=sha(b)))
            snapshots[rel] = content
            archive_records.append(dict(source=rel, preserved_path=target, extraction=prefix,
                                        sha256=sha(p.read_bytes()), crc_status='PASS',
                                        comment_hex=z.comment.hex(), entries=entries))

    final_name = 'monster_research_checkpoint_17.zip'
    final = snapshots[final_name]
    handoff_name = 'monster_publication_handoff.zip'
    handoff = snapshots[handoff_name]
    inputs = json.loads(handoff['INPUT_MANIFEST.json'])
    comparisons = []
    for rel, members in snapshots.items():
        for name, b in members.items():
            if not Path(name).name.startswith('SHA256SUMS'):
                continue
            rows = []
            seen = set()
            for line in b.decode('utf-8').splitlines():
                if not line.strip():
                    continue
                m = re.fullmatch(r'([0-9a-fA-F]{64}) [ *](.+)', line)
                assert m, (rel, name, line)
                digest, target = m.groups()
                assert target not in seen, ('Duplicate checksum target', rel, name, target)
                seen.add(target)
                actual = sha(members[target]) if target in members else None
                rows.append(dict(target=target, expected=digest.lower(), actual=actual,
                                 status='PASS' if actual == digest.lower() else 'FAIL'))
            current_cp = re.fullmatch(r'monster_research_checkpoint_(\d+)\.zip', rel)
            own = name == 'SHA256SUMS_HANDOFF.txt' or (current_cp and name == f'SHA256SUMS_checkpoint_{current_cp[1]}.txt')
            coverage = set(members) - {name} == seen if own else None
            checks.append(dict(container=rel, manifest=name, rows=rows,
                               covers_all_other_members=coverage))
        if rel != handoff_name:
            comparisons.append(dict(archive=rel, file_count=len(members),
                                    identical_to_cp17=sum(final.get(k) == v for k, v in members.items()),
                                    missing_from_cp17=[k for k in members if k not in final],
                                    different_from_cp17=[k for k, v in members.items() if k in final and v != final[k]]))

    input_checks = []
    for name, spec in inputs['archives'].items():
        b = original_bytes.get(name)
        input_checks.append(dict(kind='archive', path=name, expected=spec['sha256'],
                                 actual=sha(b) if b is not None else None,
                                 status='PASS' if b is not None and sha(b) == spec['sha256'] and len(snapshots[name]) == spec['entries'] else 'FAIL'))
    for key, content in [('cp17_members', final), ('origin_sketches', handoff)]:
        for spec in inputs[key]:
            b = content.get(spec['name'])
            input_checks.append(dict(kind=key, path=spec['name'], expected=spec['sha256'],
                                     actual=sha(b) if b is not None else None,
                                     status='PASS' if b is not None and sha(b) == spec['sha256'] and len(b) == spec['bytes'] else 'FAIL'))
    assert set(final) == {row['name'] for row in inputs['cp17_members']}

    loose_comparisons = []
    for rel, b in original_bytes.items():
        if rel in snapshots:
            continue
        matches = [dict(archive=a, member=n) for a, contents in snapshots.items()
                   for n, data in contents.items() if data == b]
        same_name = [dict(archive=a, member=rel, identical=contents[rel] == b)
                     for a, contents in snapshots.items() if rel in contents]
        loose_comparisons.append(dict(source=rel, identical_members=matches, same_name_comparisons=same_name))

    groups = collections.defaultdict(list)
    name_versions = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in records:
        groups[r['sha256']].append(r['path'])
        name_versions[Path(r.get('member', r['source'])).name][r['sha256']].append(r['path'])
    duplicate_groups = [dict(sha256=k, paths=v) for k, v in sorted(groups.items()) if len(v) > 1]
    conflicts = [dict(name=k, versions=dict(v)) for k, v in sorted(name_versions.items()) if len(v) > 1]

    historic = json.loads(handoff['CHAT_RUNTIME_INPUT_VERIFICATION.json'])
    historic_checks = []
    for row in historic['archives_checked']:
        name = row['name']
        own_manifest = f'SHA256SUMS_checkpoint_{name[-6:-4]}.txt'
        own_rows = len(snapshots[name][own_manifest].decode().splitlines()) if own_manifest in snapshots[name] else 0
        historic_checks.append(dict(kind='archive_record', path=name,
                                   status='PASS' if sha(original_bytes[name]) == row['sha256'] and len(snapshots[name]) == row['members'] and own_rows == row['historical_manifest_rows'] else 'FAIL'))
    for row in historic['sketches_checked']:
        historic_checks.append(dict(kind='sketch_record', path=row['file'],
                                   status='PASS' if sha(handoff[row['file']]) == row['sha256'] else 'FAIL'))
    historic_loose_now_archive_only = [n for n in historic['loose_copies_checked'] if n not in original_bytes]

    cp01 = [r for r in inputs['cp17_members'] if r['introduced_checkpoint'] == 1]
    cp01_checks = [dict(path=r['name'], sha256=r['sha256'],
                       standalone_matches=original_bytes.get(r['name']) == final[r['name']],
                       identical_in_archives=[n for n, files in snapshots.items() if files.get(r['name']) == final[r['name']]]) for r in cp01]

    # Reviewed, standard-library input-integrity checker only. Never run experiments.
    checker = dest / 'publication_handoff/verify_inputs.py'
    cmd = [sys.executable, '-B', '-X', 'utf8', str(checker), str(source)]
    run = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    write('provenance/HANDOFF_VERIFIER_STDOUT.json', run.stdout)
    write('provenance/HANDOFF_VERIFIER_STDERR.txt', run.stderr)
    checked = json.loads(run.stdout)
    assert run.returncode == 0 and checked['status'] == 'PASS_INPUT_INTEGRITY_ONLY', checked

    original_files = [r for r in records if r['kind'] == 'original_file']
    extracted_files = [r for r in records if r['kind'] == 'archive_member']
    cp_checks = [c for c in checks if c['container'] != handoff_name]
    summary = dict(
        status='PASS_ARCHIVAL_INTEGRITY_ONLY', date='2026-12-04',
        source_files=len(original_files), source_bytes=sum(r['bytes'] for r in original_files),
        original_archives=len(archive_records), checkpoint_archives=len(comparisons),
        extracted_files=len(extracted_files), extracted_bytes=sum(r['bytes'] for r in extracted_files),
        preserved_payload_files=len(records), preserved_payload_bytes=sum(r['bytes'] for r in records),
        cp17_files=len(final), checkpoint_manifest_instances=len(cp_checks),
        checkpoint_checksum_assertions=sum(len(c['rows']) for c in cp_checks),
        all_manifest_instances=len(checks), all_manifest_assertions=sum(len(c['rows']) for c in checks),
        input_manifest_assertions=len(input_checks), historical_report_assertions=len(historic_checks),
        historical_member_comparisons=sum(c['file_count'] for c in comparisons if c['archive'] != final_name),
        duplicate_content_groups=len(duplicate_groups), distinct_payload_contents=len(groups),
        conflicting_names=len(conflicts), checksum_failures=sum(r['status'] != 'PASS' for c in checks for r in c['rows']),
        source_changed_during_copy=False,
        standalone_cp01='Not supplied; not required by handoff or owner clarification; three original files verified',
        historical_report_loose_copies_now_only_in_archives=historic_loose_now_archive_only,
        scientific_programs_executed=0,
    )
    assert not summary['checksum_failures'] and not conflicts
    assert all(r['status'] == 'PASS' for r in input_checks + historic_checks)
    assert all(c['covers_all_other_members'] is not False for c in checks)
    assert all(not c['missing_from_cp17'] and not c['different_from_cp17'] for c in comparisons)
    assert all(r['standalone_matches'] and len(r['identical_in_archives']) == 16 for r in cp01_checks)
    assert set(original_bytes) == {p.relative_to(source).as_posix() for p in source.rglob('*') if p.is_file()}
    assert all((source / n).read_bytes() == b for n, b in original_bytes.items())

    js('provenance/RECOVERY_SUMMARY.json', summary)
    js('provenance/SOURCE_INVENTORY.json', dict(source_directory=str(source), directories=source_dirs, files=original_files))
    js('provenance/PAYLOAD_INVENTORY.json', records)
    js('provenance/ARCHIVE_INVENTORY.json', archive_records)
    js('provenance/CHECKSUM_VERIFICATION.json', dict(manifests=checks, input_manifest=input_checks))
    js('provenance/HISTORICAL_COMPARISON.json', dict(checkpoints=comparisons, checkpoint_01=cp01_checks, loose_copies=loose_comparisons))
    js('provenance/DUPLICATES_AND_CONFLICTS.json', dict(duplicate_groups=duplicate_groups, conflicting_names=conflicts))
    js('provenance/HISTORICAL_REPORT_COMPARISON.json', dict(assertions=historic_checks,
       original_status=historic['status'], current_status=summary['status'],
       historical_loose_copies_now_only_in_archives=historic_loose_now_archive_only,
       explanation='The /mnt/data historical runtime and Windows source folder have different optional loose-copy layouts. Every affected file remains in the original cumulative archives and is extracted unchanged. Historical execution itself is not recreated; byte claims are independently checked.'))
    js('provenance/RECOVERY_CONTEXT.json', dict(operation='MONSTER-RECOVERY-01',
       repository='https://github.com/pzychozen/trioctagon-physics', branch='monster-research-recovery',
       base_commit=baseline, python=sys.version, executable=sys.executable, platform=platform.platform(),
       shell='Command Prompt; conda activate torment', supplied_checker_command=cmd,
       supplied_checker_exit=run.returncode, unchanged_source=True,
       original_checkout='Existing main checkout had unrelated tracked and untracked changes; isolated recovery worktree used.',
       conventions=['Top-level research collections and separate provenance', 'Root .gitattributes disables newline normalization', 'LICENSE_SCOPE.md does not blanket-license scientific files'],
       authority='Current MONSTER-RECOVERY-01 explicitly authorizes archival GitHub preservation of all original files, images, archives and handoff evidence. Manuscript, scientific reproduction, Zenodo and kernel work remain out of scope.',
       intake='Initial folder had 61 files. Owner then supplied six Library-recovered files and clarified that a standalone CP01 ZIP may never have existed. Final inventory includes all 67 files.'))

    text('.gitattributes', '# Preserve all original and extracted bytes without clean filters.\n* -text -filter -ident\n')
    write('provenance/build_recovery.py', Path(__file__).read_bytes())
    text('provenance/SOURCE_MANIFEST.sha256', ''.join(f"{r['sha256']}  {r['source']}\n" for r in original_files))
    text('provenance/INVENTORY.tsv', 'recovery_path\tkind\tsource_file\tarchive_member\tbytes\tsha256\n' + ''.join(
        f"{r['path']}\t{r['kind']}\t{r['source']}\t{r.get('member', '')}\t{r['bytes']}\t{r['sha256']}\n" for r in records))

    stages = []
    for n in range(1, 18):
        note = next(r['name'] for r in inputs['cp17_members'] if r['introduced_checkpoint'] == n and r['name'].endswith('_research_note.md'))
        stem = note.removesuffix('_research_note.md')
        lines = final[note].decode('utf-8').splitlines()
        title = next((line[3:] for line in lines if line.startswith('## ')), lines[0].lstrip('# ')) if n >= 3 else lines[0].lstrip('# ')
        date = '3 December 2026' if n < 12 else ('3–4 December 2026' if n == 12 else '4 December 2026')
        prefix = f'checkpoints/checkpoint_{max(2,n):02d}/'
        archive = f'[ZIP](original_archives/monster_research_checkpoint_{n:02d}.zip)' if n >= 2 else 'Included in CP02; no separate ZIP required'
        stages.append(f"| {n:02d} | {date} | {title.replace('|', '&#124;')} | [Note]({prefix+note}) · [Experiment]({prefix+stem+'_experiment.py'}) · [Results]({prefix+stem+'_results.json'}) | {archive} |")
    readme = '''# Monster research recovery

**Research awaiting scientific review.** This collection preserves the existing investigation through Checkpoint 17. Hash verification establishes byte identity, not mathematical correctness, novelty or scientific acceptance.

Start with the [Checkpoint 17 note](checkpoints/checkpoint_17/monster_phase_kernel_research_note.md), its [experiment source](checkpoints/checkpoint_17/monster_phase_kernel_experiment.py), and [saved results](checkpoints/checkpoint_17/monster_phase_kernel_results.json). The [complete cumulative collection](checkpoints/checkpoint_17/) contains every retained research dependency.

The original [publication work order](publication_handoff/CODEX_MONSTER_PUBLICATION_WORK_ORDER.md), [source register](publication_handoff/SOURCE_REGISTER.md), [historical chat verification](publication_handoff/CHAT_RUNTIME_INPUT_VERIFICATION.json), and [publication handoff ZIP](original_archives/monster_publication_handoff.zip) are preserved unchanged. They are context for GPT's next scientific direction. This recovery executes only MONSTER-RECOVERY-01, and does not start the work order's later scientific or publication stages.

## Chronological checkpoint index

Numbering follows the original handoff's INPUT_MANIFEST.json. Dates follow the research notes. Each available ZIP is preserved, and each extracted checkpoint retains its complete member paths and bytes. CP01's three original research files match CP02 through CP17 and the original input manifest; the owner confirmed that a separately numbered CP01 ZIP is not required.

| Checkpoint | Research date | Note title | Individual research files | Original archive |
|---|---|---|---|---|
''' + '\n'.join(stages) + '''

## Drawings and figures

The handoff preserves three original author sketches: [18:55:49](publication_handoff/origin_sketches/image%2820261203-185549%29.png), [19:11:35](publication_handoff/origin_sketches/image%2820261203-191135%29.png), and [19:28:06](publication_handoff/origin_sketches/image%2820261203-192806%29.png). The [spherical geometry figure](checkpoints/checkpoint_17/monster_spherical_geometry.png) and its [generator](checkpoints/checkpoint_17/monster_spherical_figure.py) are retained. The separately saved ChatGPT-named PNG is byte-identical to the spherical figure and remains under its original filename in `originals/`.

## Collection and provenance

- `original_archives/`: all 16 cumulative checkpoint ZIPs and the original handoff ZIP, unchanged.
- `originals/`: every separately saved non-archive file, unchanged, including duplicate copies.
- `checkpoints/`: full accessible extraction of CP02–CP17; CP17 contains the complete 17-stage research chain.
- `publication_handoff/`: the exact original handoff extraction, including its README, manifests, checker and three sketches.
- `provenance/`: new recovery inventories, checksum evidence, historical comparisons and recovery tooling; these are separate from the original research.

See the [recovery report](RECOVERY_REPORT.md), [complete payload inventory](provenance/INVENTORY.tsv), [archive member inventory](provenance/ARCHIVE_INVENTORY.json), [verification summary](provenance/RECOVERY_SUMMARY.json), and [recovery SHA-256 manifest](MANIFEST.sha256). The manifest covers every recovery file except itself; its own hash is reported in the external publication receipt. Inventory and manifest paths are relative to this directory unless explicitly labeled otherwise.

Original private-review/publication-pending wording is preserved as historical evidence. The owner's later MONSTER-RECOVERY-01 instruction authorizes archival GitHub preservation of the original drawings and complete handoff. It does not grant a new license or scientific acceptance, authorize a journal/Zenodo release, or activate the handoff's subsequent tasks. The repository's LICENSE_SCOPE.md continues to apply.

No original document was edited, no research experiment was run, and no unrelated TriOctagon mathematics, publications or kernels were modified.
'''
    text('README.md', readme)
    table = '\n'.join(f"| {c['archive']} | {c['file_count']} | {c['identical_to_cp17']} | 0 | 0 |" for c in comparisons)
    report = f'''# MONSTER-RECOVERY-01 recovery report

Recovery date: 4 December 2026. Repository: `pzychozen/trioctagon-physics`. Branch: `monster-research-recovery`. Base commit: `{baseline}`. The final archival commit is this report's Git commit; publication and fresh-fetch verification identifiers are recorded in the external closeout receipt to avoid a self-referential second commit.

## Inventory and recovery

Preserved all **{summary['source_files']} original files ({summary['source_bytes']:,} bytes)** from the recursively inspected source directory. This includes 16 checkpoint ZIPs (CP02–CP17), the original handoff ZIP, and 50 separately saved files. All 17 research notes, all 17 experiment scripts, all 17 saved result JSONs, the figure generator, the spherical diagram, three original author sketches, and all supplied handoff evidence are accessible individually.

The extracted archives contribute **{summary['extracted_files']} files ({summary['extracted_bytes']:,} bytes)**. Including retained originals and deliberately preserved duplicates, the archival payload is **{summary['preserved_payload_files']} files ({summary['preserved_payload_bytes']:,} bytes)** before new recovery documentation and evidence. The final file count and stored byte total, including recovery metadata, are in the external publication receipt. The complete source-to-recovery mapping is [INVENTORY.tsv](provenance/INVENTORY.tsv); [PAYLOAD_INVENTORY.json](provenance/PAYLOAD_INVENTORY.json) contains the same byte-level inventory.

The initial intake contained 61 files. The owner then restored six files from the ChatGPT Library into the source folder: CP02 ZIP, CP03 ZIP, publication handoff ZIP, publication work order, source register and historical runtime verification JSON. The final 67-file scan supersedes the initial availability finding. Nothing was silently omitted or substituted.

## Integrity verification

SHA-256 was calculated for every original file and every archive member. All **17 ZIPs pass CRC verification**. Member order, names, sizes, timestamps, ZIP attributes, extra fields and comments are inventoried; original ZIP bytes preserve their exact structure. Extracted files preserve content bytes and paths; filesystem timestamps are not claimed to recreate the original archive filesystem.

All **15 distinct historical checkpoint manifests** (CP03–CP17), present in **{summary['checkpoint_manifest_instances']} archive copies**, pass all **{summary['checkpoint_checksum_assertions']:,} checksum assertions**. The handoff manifest passes all 9 entries, making **{summary['all_manifest_assertions']:,} assertions across {summary['all_manifest_instances']} manifest instances**, with zero failures. Each checkpoint's own manifest covers every other member of that checkpoint; the handoff manifest covers all its other members. CP02 contains no historical checksum file; it is checked against the handoff's independently retained hashes.

The original INPUT_MANIFEST.json passes all **{len(input_checks)} identities**: 16 original ZIP hashes and member counts, all 68 CP17 members and sizes, and all three original sketch hashes and sizes. The copied original input checker was reviewed and run read-only in Command Prompt after `conda activate torment`; exit code 0, `PASS_INPUT_INTEGRITY_ONLY`. Its unmodified stdout and stderr are preserved in provenance. Our independent checker additionally verifies every embedded historical manifest copy and the handoff manifest.

Checkpoint 17 ZIP SHA-256: `{sha(original_bytes[final_name])}`.

## Historical checkpoint comparison

Every one of the **{summary['historical_member_comparisons']} members in CP02–CP16** is present byte-for-byte in CP17. CP17's own 68 entries also match the original input manifest. No historical file is missing or changed in the cumulative archive.

| Archive | Files | Identical to CP17 | Missing | Different |
|---|---:|---:|---:|---:|
{table}

CP01 is represented by `monster_cube_research_note.md`, `monster_cube_experiment.py` and `monster_cube_results.json`. All three standalone source files match the original input manifest and their occurrences in all 16 cumulative ZIPs. No CP01 ZIP was supplied; both the original work order and the owner's clarification state that it is not required. No replacement ZIP was invented.

## Duplicates, conflicts and remaining evidence differences

The preserved payload has **{len(groups)} distinct byte contents** and **{len(duplicate_groups)} duplicate-content groups**. All copies remain preserved. There are **zero same-filename byte conflicts**, zero missing manifest targets, and zero unresolved required-input discrepancies. The three loose handoff documents exactly match the ZIP copies. The ChatGPT-named PNG exactly matches `monster_spherical_geometry.png`.

The historical `/mnt/data` record lists **{len(historic_loose_now_archive_only)} loose copies** that are not loose files under their canonical names in the Windows folder: {', '.join('`'+n+'`' for n in historic_loose_now_archive_only)}. They are all present and verified in the cumulative archives. For the spherical figure, an identical loose copy also exists under the ChatGPT image filename. These are storage-layout differences, not lost content or checksum failures.

The reported historical archive hashes, member counts, manifest row counts and sketch hashes were independently matched (**{len(historic_checks)} historical-record comparisons**). Thus the earlier historical-file and checksum verification report is corroborated for every available retained input. This does not reconstruct the lost conversation verbatim or certify its unrecorded statements. No mathematical result was re-executed or scientifically validated.

## Repository organization and authorization

Existing conventions were inspected: separate top-level research collections, provenance records, byte-preserving Git attributes and limited software licensing. A dedicated `MONSTER_RESEARCH/` collection keeps this recovered investigation together. The base checkout had unrelated edits; a clean isolated worktree from the fetched remote main was used. All archival changes are confined to this collection. The accepted local research reference remains untouched.

MONSTER-RECOVERY-01 expressly authorizes preservation of the complete investigation, original drawings, archives and handoff evidence on the dedicated GitHub branch. That later instruction governs this archival operation despite historical private-review or future-release wording preserved inside the original handoff. It does not activate manuscript preparation, scientific reproduction, new experiments, Zenodo publication or quantum-kernel development. **Research awaits scientific review.**

## Remote byte verification

After the single archival commit is published, the branch must be fetched into a new independent Git object database. Every remote `MONSTER_RESEARCH/` blob must be compared to the local MANIFEST.sha256, including exact path-set equality; the remote manifest itself must match the locally recorded manifest bytes. The external closeout receipt records the actual commit, manifest hash, counts and result after this check. This prepublication report makes no premature remote-pass claim.

## Reverification

`provenance/verify_recovery.py` checks the complete recovery manifest, original-to-extracted correspondence, all embedded checksum manifests, the original input manifest, historical snapshot consistency and CP01 files without importing or running research code. Run it in Command Prompt after `conda activate torment`. A fresh publication fetch is separately verified by `provenance/verify_git_archive.py`. Reverification concerns archival bytes only.
'''
    text('RECOVERY_REPORT.md', report)
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
