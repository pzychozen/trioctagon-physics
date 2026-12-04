# MONSTER-RECOVERY-01 recovery report

Recovery date: 4 December 2026. Repository: `pzychozen/trioctagon-physics`. Branch: `monster-research-recovery`. Base commit: `73589d690cc87eec038fdb086d60e18280b5ec02`. The final archival commit is this report's Git commit; publication and fresh-fetch verification identifiers are recorded in the external closeout receipt to avoid a self-referential second commit.

## Inventory and recovery

Preserved all **67 original files (12,874,624 bytes)** from the recursively inspected source directory. This includes 16 checkpoint ZIPs (CP02–CP17), the original handoff ZIP, and 50 separately saved files. All 17 research notes, all 17 experiment scripts, all 17 saved result JSONs, the figure generator, the spherical diagram, three original author sketches, and all supplied handoff evidence are accessible individually.

The extracted archives contribute **618 files (24,556,392 bytes)**. Including retained originals and deliberately preserved duplicates, the archival payload is **686 files (37,436,920 bytes)** including the later motivation attachment before new recovery documentation and evidence. The final file count and stored byte total, including recovery metadata, are in the external publication receipt. The complete source-to-recovery mapping is [INVENTORY.tsv](provenance/INVENTORY.tsv); [PAYLOAD_INVENTORY.json](provenance/PAYLOAD_INVENTORY.json) contains the same byte-level inventory.

The initial intake contained 61 files. The owner then restored six files from the ChatGPT Library into the source folder: CP02 ZIP, CP03 ZIP, publication handoff ZIP, publication work order, source register and historical runtime verification JSON. The final 67-file scan supersedes the initial availability finding. Nothing was silently omitted or substituted.

## Supplemental opening-conversation provenance

After the first branch push and before final remote verification, the owner supplied `Pasted text.txt` and requested preservation as `ORIGINAL_RESEARCH_MOTIVATION.md` alongside the drawings. The **5,904-byte** attachment is copied without any textual changes to [the requested file](publication_handoff/origin_sketches/ORIGINAL_RESEARCH_MOTIVATION.md), accompanied by a separate [provenance notice](publication_handoff/origin_sketches/PROVENANCE_NOTICE.md). Its SHA-256 is `a3e1d72d82fd2da24e629d5688889e70f024527107cf07cd4a0be9a4b446a1a6`. It is historical motivation, not independently verified mathematical evidence; CP01's original technical records remain authoritative. No dialogue was reconstructed.

This brings the total original inputs to **68 files (12,880,528 bytes)**: 67 source-folder files plus one supplied attachment. The source-folder inventory remains unchanged. The new file is a clearly identified later supplement, not an original member of the handoff ZIP. Its source mapping is in [SUPPLEMENTAL_PROVENANCE.json](provenance/SUPPLEMENTAL_PROVENANCE.json) and the complete payload inventory. The just-published recovery commit is amended with an explicit lease against its known branch head so the final branch still contains one scoped archival commit. The final remote byte check applies to the resulting commit.

## Integrity verification

SHA-256 was calculated for every original file and every archive member. All **17 ZIPs pass CRC verification**. Member order, names, sizes, timestamps, ZIP attributes, extra fields and comments are inventoried; original ZIP bytes preserve their exact structure. Extracted files preserve content bytes and paths; filesystem timestamps are not claimed to recreate the original archive filesystem.

All **15 distinct historical checkpoint manifests** (CP03–CP17), present in **120 archive copies**, pass all **3,560 checksum assertions**. The handoff manifest passes all 9 entries, making **3,569 assertions across 121 manifest instances**, with zero failures. Each checkpoint's own manifest covers every other member of that checkpoint; the handoff manifest covers all its other members. CP02 contains no historical checksum file; it is checked against the handoff's independently retained hashes.

The original INPUT_MANIFEST.json passes all **87 identities**: 16 original ZIP hashes and member counts, all 68 CP17 members and sizes, and all three original sketch hashes and sizes. The copied original input checker was reviewed and run read-only in Command Prompt after `conda activate torment`; exit code 0, `PASS_INPUT_INTEGRITY_ONLY`. Its unmodified stdout and stderr are preserved in provenance. Our independent checker additionally verifies every embedded historical manifest copy and the handoff manifest.

Checkpoint 17 ZIP SHA-256: `55611fb5243558a3381ba21b08fe747cec9f1cd52ba14b42987b7c4abf544c83`.

## Historical checkpoint comparison

Every one of the **540 members in CP02–CP16** is present byte-for-byte in CP17. CP17's own 68 entries also match the original input manifest. No historical file is missing or changed in the cumulative archive.

| Archive | Files | Identical to CP17 | Missing | Different |
|---|---:|---:|---:|---:|
| monster_research_checkpoint_02.zip | 8 | 8 | 0 | 0 |
| monster_research_checkpoint_03.zip | 12 | 12 | 0 | 0 |
| monster_research_checkpoint_04.zip | 16 | 16 | 0 | 0 |
| monster_research_checkpoint_05.zip | 20 | 20 | 0 | 0 |
| monster_research_checkpoint_06.zip | 24 | 24 | 0 | 0 |
| monster_research_checkpoint_07.zip | 28 | 28 | 0 | 0 |
| monster_research_checkpoint_08.zip | 32 | 32 | 0 | 0 |
| monster_research_checkpoint_09.zip | 36 | 36 | 0 | 0 |
| monster_research_checkpoint_10.zip | 40 | 40 | 0 | 0 |
| monster_research_checkpoint_11.zip | 44 | 44 | 0 | 0 |
| monster_research_checkpoint_12.zip | 48 | 48 | 0 | 0 |
| monster_research_checkpoint_13.zip | 52 | 52 | 0 | 0 |
| monster_research_checkpoint_14.zip | 56 | 56 | 0 | 0 |
| monster_research_checkpoint_15.zip | 60 | 60 | 0 | 0 |
| monster_research_checkpoint_16.zip | 64 | 64 | 0 | 0 |
| monster_research_checkpoint_17.zip | 68 | 68 | 0 | 0 |

CP01 is represented by `monster_cube_research_note.md`, `monster_cube_experiment.py` and `monster_cube_results.json`. All three standalone source files match the original input manifest and their occurrences in all 16 cumulative ZIPs. No CP01 ZIP was supplied; both the original work order and the owner's clarification state that it is not required. No replacement ZIP was invented.

## Duplicates, conflicts and remaining evidence differences

The preserved payload has **96 distinct byte contents** and **70 duplicate-content groups**. All copies remain preserved. There are **zero same-filename byte conflicts**, zero missing manifest targets, and zero unresolved required-input discrepancies. The three loose handoff documents exactly match the ZIP copies. The ChatGPT-named PNG exactly matches `monster_spherical_geometry.png`.

The historical `/mnt/data` record lists **12 loose copies** that are not loose files under their canonical names in the Windows folder: `monster_spherical_geometry.png`, `SHA256SUMS_checkpoint_07.txt`, `SHA256SUMS_checkpoint_08.txt`, `SHA256SUMS_checkpoint_09.txt`, `SHA256SUMS_checkpoint_10.txt`, `SHA256SUMS_checkpoint_11.txt`, `SHA256SUMS_checkpoint_12.txt`, `SHA256SUMS_checkpoint_13.txt`, `SHA256SUMS_checkpoint_14.txt`, `SHA256SUMS_checkpoint_15.txt`, `SHA256SUMS_checkpoint_16.txt`, `SHA256SUMS_checkpoint_17.txt`. They are all present and verified in the cumulative archives. For the spherical figure, an identical loose copy also exists under the ChatGPT image filename. These are storage-layout differences, not lost content or checksum failures.

The reported historical archive hashes, member counts, manifest row counts and sketch hashes were independently matched (**19 historical-record comparisons**). Thus the earlier historical-file and checksum verification report is corroborated for every available retained input. This does not reconstruct the lost conversation verbatim or certify its unrecorded statements. No mathematical result was re-executed or scientifically validated.

## Repository organization and authorization

Existing conventions were inspected: separate top-level research collections, provenance records, byte-preserving Git attributes and limited software licensing. A dedicated `MONSTER_RESEARCH/` collection keeps this recovered investigation together. The base checkout had unrelated edits; a clean isolated worktree from the fetched remote main was used. All archival changes are confined to this collection. The accepted local research reference remains untouched.

MONSTER-RECOVERY-01 expressly authorizes preservation of the complete investigation, original drawings, archives and handoff evidence on the dedicated GitHub branch. That later instruction governs this archival operation despite historical private-review or future-release wording preserved inside the original handoff. It does not activate manuscript preparation, scientific reproduction, new experiments, Zenodo publication or quantum-kernel development. **Research awaits scientific review.**

## Remote byte verification

After the single archival commit is published, the branch must be fetched into a new independent Git object database. Every remote `MONSTER_RESEARCH/` blob must be compared to the local MANIFEST.sha256, including exact path-set equality; the remote manifest itself must match the locally recorded manifest bytes. The external closeout receipt records the actual commit, manifest hash, counts and result after this check. This prepublication report makes no premature remote-pass claim.

## Reverification

`provenance/verify_recovery.py` checks the complete recovery manifest, original-to-extracted correspondence, all embedded checksum manifests, the original input manifest, historical snapshot consistency and CP01 files without importing or running research code. Run it in Command Prompt after `conda activate torment`. A fresh publication fetch is separately verified by `provenance/verify_git_archive.py`. Reverification concerns archival bytes only.
