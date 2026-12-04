# Standalone reproducibility guide

This package contains everything needed as scientific input: the byte-preserved CP17 cumulative archive, all 68 accessible members, hashes, the public runner and dependency pins. No private ZIP, excluded runner, absolute host path or download of historical inputs is needed. The historical source/result files are immutable reference records, including their known errata; manuscript corrections are separate.

## Environment

Before creating an environment, verify the downloaded ZIP against its external transport receipt, then run `python tools/verify_manifest.py` from the extracted package root. This standard-library check covers every allowlisted file except the manifest itself; the external receipt identifies the manifest. It does not execute research code.

Tested baseline: Python 3.11.15, NumPy 2.4.4, SciPy 1.17.1, SymPy 1.14.0 and mpmath 1.3.0. The supplied public-route receipt records the actual clean environment. On the author's host start **Command Prompt** and `conda activate torment`; the following creates a disposable environment without changing that environment's installed packages. From this package root:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r reproduction\requirements.txt
.venv\Scripts\python reproduction\run.py --dry-run all > dry-run.json
.venv\Scripts\python reproduction\run.py --checkpoint 1 --run-id smoke01
```

On POSIX use `.venv/bin/python` and forward slashes. On a managed host, pip may need its trusted corporate/OS CA bundle configured (for example `--cert trusted-ca.pem`); retain certificate verification. The clean-host test used the Windows trusted ROOT/CA stores after the initial default-trust installation failed. No host certificate bundle is distributed. Compatible wheels must be obtainable for installation, or predownloaded in a local wheelhouse; execution itself needs no network. Other Python/package versions are not certified by these receipts. The runner reports and rejects mismatching scientific package pins instead of silently weakening comparison. Figure drawing separately uses figure-requirements.txt; the generated assets are supplied, so typesetting needs no scientific packages or figure regeneration.

## Execution and preservation

The runner verifies the original ZIP hash, CRCs, exact 68-member set, every member hash and the accessible copies before any scientific execution. Dry-run compiles all relevant source dependencies without importing or executing research, checks local file dependencies, result JSON, package versions and the exact per-checkpoint command. It is a static readiness check, not proof that all execution branches were rerun.

Each actual run copies all verified cumulative inputs to `_runs/CPnn/<run-id>/execution`. It refuses an existing run ID. Golden output is separately preserved as `reference.json`. For file-writing scripts the disposable target result is removed before launch, so a script that fails to write cannot accidentally pass using the old golden file. No retained input is removed or overwritten. Dependencies between checkpoints use the hash-verified retained outputs in each fresh copy; running all stages tests each original computation against its own accepted inputs, rather than silently feeding changed results downstream.

The wrapper records raw stdout/stderr, `actual.json`, `reference.json`, source/output hashes, versions, deterministic thread controls, exit code, changed files and all recursive JSON differences with paths. CP01–08 emit JSON on stdout. CP09–17 write JSON to the named result file and can emit progress text on stdout. These modes are explicit below. Equality is type-sensitive exact parsed JSON; newline-only byte differences are reported separately. A failure, missing result, malformed JSON or unexpected file change returns nonzero and preserves the attempt for inspection. Never repair golden data to obtain a pass.

To reproduce another checkpoint, replace `1` in the command by 2 through 17 and choose an unused run ID. Ascending order is easiest to inspect, although every isolated run already contains its frozen prerequisites. Full seventeen-stage validation was completed in the accepted A1–B baseline; the publication packaging test deliberately repeats only CP01 and CP09 to exercise both output modes, plus dry-run checks of all seventeen. Do not call the packaging smoke run a new full reproduction.

## Checkpoint commands and output modes

| CP | Unchanged script | Original result convention |
|---|---|---|
| 01 | `monster_cube_experiment.py` | JSON on stdout |
| 02 | `monster_spherical_experiment.py` | JSON on stdout |
| 03 | `monster_multiplication_experiment.py` | JSON on stdout |
| 04 | `monster_griess_experiment.py` | JSON on stdout |
| 05 | `monster_extraspecial_experiment.py` | JSON on stdout |
| 06 | `monster_selection_experiment.py` | JSON on stdout |
| 07 | `monster_gluing_experiment.py` | JSON on stdout |
| 08 | `monster_boundary_inverse_experiment.py` | JSON on stdout |
| 09 | `monster_symmetry_lift_experiment.py` | Writes `monster_symmetry_lift_results.json` |
| 10 | `monster_triality_experiment.py` | Writes `monster_triality_results.json` |
| 11 | `monster_conjugacy_experiment.py` | Writes `monster_conjugacy_results.json` |
| 12 | `monster_reconnection_experiment.py` | Writes `monster_reconnection_results.json` |
| 13 | `monster_local_rewiring_experiment.py` | Writes `monster_local_rewiring_results.json` |
| 14 | `monster_nearest_lift_experiment.py` | Writes `monster_nearest_lift_results.json` |
| 15 | `monster_frame_order_experiment.py` | Writes `monster_frame_order_results.json` |
| 16 | `monster_shimakura_experiment.py` | Writes `monster_shimakura_results.json` |
| 17 | `monster_phase_kernel_experiment.py` | Writes `monster_phase_kernel_results.json` |

## Evidence and limitations

`evidence/ACCEPTED_REPRODUCTION_SUMMARY.json` is a privacy-minimized, hash-identified transcription of the accepted seventeen-run ledger. `evidence/PUBLIC_ROUTE_CHECKS.json` and `evidence/smoke/` record the real public-only test. The accepted full validation ZIP remains privately preserved but is not needed to execute these commands. The current package does not redistribute it, original conversation/drawings, private reviews, scholarly full-text downloads or mmgroup software.

`evidence/EXTERNAL_MMGROUP_SUMMARY.md` preserves the external comparison scope and failed-attempt disclosures. The mmgroup invariant fallback and its 231 upstream test passes do not supply a full CP11/CP17 basis adapter. Imported Griess/VOA premises, bounded proof qualifications and historical negative results remain in the claim/source maps. Original notes may retain preparation-era review wording; current scientific dispositions are in `shared/REVISION_DISPOSITIONS.md`.

Package hashes establish identity, not mathematical truth. Verify the release's external transport hash and the package MANIFEST.sha256 before relying on its hash configuration. Scientific review and final release approval are separate from successful execution.
