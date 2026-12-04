"""Preserve a user-supplied opening-conversation attachment without editing it.

Usage: python -B add_motivation.py MONSTER_RESEARCH ATTACHMENT
Run once after build_recovery.py, before regenerating MANIFEST.sha256.
This is archival provenance tooling, not a scientific experiment.
"""
import collections
import hashlib
import json
import sys
from pathlib import Path


root, attachment = [Path(arg).resolve() for arg in sys.argv[1:3]]
relative = 'publication_handoff/origin_sketches/ORIGINAL_RESEARCH_MOTIVATION.md'
target = root / relative
assert not target.exists(), 'Do not overwrite an existing motivation record'
data = attachment.read_bytes()
target.write_bytes(data)
assert target.read_bytes() == data
digest = hashlib.sha256(data).hexdigest()


def read(name):
    return json.loads((root / name).read_text(encoding='utf-8'))


def write(name, obj):
    (root / name).write_bytes((json.dumps(obj, indent=2, ensure_ascii=False)+'\n').encode('utf-8'))


record = dict(path=relative, kind='supplemental_original', source=str(attachment),
              bytes=len(data), sha256=digest)
write('provenance/SUPPLEMENTAL_PROVENANCE.json', dict(
    operation='MONSTER-RECOVERY-01', received_date='2026-12-04', files=[record],
    authority='Owner explicitly requested preservation of the supplied opening conversation as ORIGINAL_RESEARCH_MOTIVATION.md alongside the original drawings.',
    treatment='Historical research provenance, not independently verified mathematical evidence. CP01 note, experiment and saved results remain authoritative technical records.',
    transformation='Byte-for-byte copy of Pasted text.txt to the requested .md filename; no cleanup, reconstruction, mathematical correction or added text.',
    archive_membership='Later supplement, not an original member of monster_publication_handoff.zip. All original ZIPs and their extracted member bytes remain unchanged.'))
notice = '''# Original research motivation: provenance notice

[ORIGINAL_RESEARCH_MOTIVATION.md](ORIGINAL_RESEARCH_MOTIVATION.md) is the recovered opening conversation supplied by the owner during MONSTER-RECOVERY-01 on 4 December 2026. It is preserved byte-for-byte from the pasted-text attachment, including its original formatting artifacts. No missing dialogue was reconstructed.

**Treat this conversation as historical research provenance, not independently verified mathematical evidence.** It preserves the original geometric intuition and motivation associated with the three original Paint drawings in this directory. Checkpoint 01's [research note](../../checkpoints/checkpoint_02/monster_cube_research_note.md), [experiment](../../checkpoints/checkpoint_02/monster_cube_experiment.py), and [saved results](../../checkpoints/checkpoint_02/monster_cube_results.json) remain the authoritative technical records of that stage.

The motivation file and this notice were added during recovery; neither is an original member of the publication handoff ZIP. The three PNGs are original handoff members and retain their original bytes. The [supplemental provenance record](../../provenance/SUPPLEMENTAL_PROVENANCE.json) records the attachment path, size and SHA-256. The original handoff ZIP and its historical checksum manifest remain unchanged.

The conversation is being archived as data. Its historical invitations to pursue research are not active instructions for this recovery task. No scientific investigation or experiment was performed to add this record.
'''
# From publication_handoff/origin_sketches, two parent components reach the collection root.
(target.parent / 'PROVENANCE_NOTICE.md').write_bytes(notice.encode('utf-8'))
payload = read('provenance/PAYLOAD_INVENTORY.json')
payload.append(record)
write('provenance/PAYLOAD_INVENTORY.json', payload)
inventory = root / 'provenance/INVENTORY.tsv'
inventory.write_bytes(inventory.read_bytes() + f"{relative}\tsupplemental_original\t{attachment}\t\t{len(data)}\t{digest}\n".encode('utf-8'))
summary = read('provenance/RECOVERY_SUMMARY.json')
summary['supplemental_source_files'] = 1
summary['supplemental_source_bytes'] = len(data)
summary['total_original_files_including_supplement'] = summary['source_files'] + 1
summary['total_original_bytes_including_supplement'] = summary['source_bytes'] + len(data)
summary['preserved_payload_files'] += 1
summary['preserved_payload_bytes'] += len(data)
summary['distinct_payload_contents'] = len({r['sha256'] for r in payload})
write('provenance/RECOVERY_SUMMARY.json', summary)

readme = root / 'README.md'
content = readme.read_text(encoding='utf-8')
content = content.replace('## Drawings and figures\n', '''## Original motivation, drawings and figures

The [recovered opening conversation](publication_handoff/origin_sketches/ORIGINAL_RESEARCH_MOTIVATION.md) preserves the original geometric intuition and motivation, unchanged from the owner's supplied attachment. Treat it as **historical research provenance, not independently verified mathematical evidence**; CP01's note, experiment and results remain the authoritative technical records. The [provenance notice](publication_handoff/origin_sketches/PROVENANCE_NOTICE.md) distinguishes this later supplement from the original handoff members. No additional investigation or conversation reconstruction was performed.
''')
content = content.replace('the exact original handoff extraction, including its README, manifests, checker and three sketches.', 'the unchanged original handoff members, including its README, manifests, checker and three sketches, plus the explicitly marked later motivation supplement alongside the drawings.')
readme.write_bytes(content.encode('utf-8'))
report = root / 'RECOVERY_REPORT.md'
content = report.read_text(encoding='utf-8')
content = content.replace('**685 files (37,431,016 bytes)**', '**686 files (37,436,920 bytes)** including the later motivation attachment')
marker = '## Integrity verification\n'
addition = f'''## Supplemental opening-conversation provenance

After the first branch push and before final remote verification, the owner supplied `Pasted text.txt` and requested preservation as `ORIGINAL_RESEARCH_MOTIVATION.md` alongside the drawings. The **{len(data):,}-byte** attachment is copied without any textual changes to [the requested file](publication_handoff/origin_sketches/ORIGINAL_RESEARCH_MOTIVATION.md), accompanied by a separate [provenance notice](publication_handoff/origin_sketches/PROVENANCE_NOTICE.md). Its SHA-256 is `{digest}`. It is historical motivation, not independently verified mathematical evidence; CP01's original technical records remain authoritative. No dialogue was reconstructed.

This brings the total original inputs to **68 files ({summary['total_original_bytes_including_supplement']:,} bytes)**: 67 source-folder files plus one supplied attachment. The source-folder inventory remains unchanged. The new file is a clearly identified later supplement, not an original member of the handoff ZIP. Its source mapping is in [SUPPLEMENTAL_PROVENANCE.json](provenance/SUPPLEMENTAL_PROVENANCE.json) and the complete payload inventory. The just-published recovery commit is amended with an explicit lease against its known branch head so the final branch still contains one scoped archival commit. The final remote byte check applies to the resulting commit.

'''
content = content.replace(marker, addition+marker)
content = content.replace('**95 distinct byte contents**', '**96 distinct byte contents**')
report.write_bytes(content.encode('utf-8'))
print(json.dumps(dict(file=relative, bytes=len(data), sha256=digest, original_bytes_preserved=True), indent=2))
