# CODEX WORK ORDER — TriOctagon / Monster research publication

**Issued:** 4 December 2026  
**Scope:** Consolidate, independently validate, prepare and publish the existing seventeen research checkpoints. Close this investigation before opening the quantum-kernel project.  
**Status:** Author has requested a publication work plan. This document defines a proposed four-paper series and staged execution; it is not a scientific acceptance certificate or permission to bypass final release approval.  
**Owner:** Hilmir Frímann Halldórsson (confirm exact publication metadata against the accepted repository records).  
**Execution roles:** Codex — local implementation, reproduction, manuscript preparation and release packaging; GPT — scientific steering and acceptance review; Claude — separate critical review; owner/operator — decisions about disputed mathematics, public licensing, final release approval, Git writes and Zenodo publication.

## 0. Objective and scope lock

The original question was why the Monster exists. The seventeen checkpoints now contain a conditional construction starting from a new geometric registration, moving through classical coding and algebraic structures to explicit actions of a known Monster stabilizer. They also develop an extensible network of cells with a separate boundary/inverse and reconnection theory. The final finite-field result provides a possible starting point for quantum software.

The purpose of publication is to communicate the actual mathematics, not to turn every successful calculation into a novelty claim. Do not title or describe the work as a proof of the universal origin of the Monster, a derivation of the physical universe, a derivation of quantum theory, or an implementation of quantum computation by the native continuous kernel. Do not assert that the work is peer reviewed. Distinguish the owner's geometric intuition, classical imported results, new definitions, proved consequences, bounded exact experiments, and open problems.

**No new exploratory research loop.** Resolve concrete proof, reference, implementation or reproduction defects as needed for publication; preserve negative results. If a claim cannot be supported, qualify or omit it from the paper and retain the reason and original record. Do not extend the group construction, choose another model, redo unrelated TriOctagon work, or begin the quantum kernel merely to fill a gap in a manuscript. Escalate only actual scientific/design choices or release blockers. Work on unaffected material while a blocker is being reviewed.

## 1. Inputs and frozen authority

### 1.1 Local source material

The owner saved the research files in:

```text
C:\Users\Notandi\Desktop\monster
```

The canonical cumulative input is `monster_research_checkpoint_17.zip`, with the earlier checkpoint ZIPs, original standalone files and intermediate result records retained for historical audit. CP01 is the cube note, experiment and JSON, already included in CP02. There is no requirement for a separately numbered CP01 ZIP.

This handoff includes:

- `INPUT_MANIFEST.json`: hashes of the sixteen ZIPs CP02–CP17, all 68 entries in CP17, and the three original author sketches supplied in the conversation.
- `SOURCE_REGISTER.md`: all 17 note titles and reference locations, the 56 distinct recorded source URLs with occurrence mapping, verbatim source-register excerpts from the notes, and additional earlier conversation leads. These excerpts are not independently verified quotations from external literature.
- `verify_inputs.py`: standard-library, read-only verification of the saved archive bytes and their cumulative contents. It performs no scientific computation.
- `origin_sketches/`: original three Paint images, preserved byte-for-byte for geometric provenance and review. Publication of these images is a separate decision; do not automatically copy private input material to GitHub or Zenodo.

The handoff was prepared against the actual files available in the chat runtime. The CP17 ZIP SHA-256 was:

```text
55611fb5243558a3381ba21b08fe747cec9f1cd52ba14b42987b7c4abf544c83
```

CP17 contains 68 entries: 67 manifest-covered entries plus its own SHA256SUMS file. All 16 available cumulative archives passed ZIP integrity checks, their historical member bytes matched the final archive, and all 15 available historical checksum manifests (CP03–CP17) passed. The 17 research notes were inspected for their headings, sources and reproduction instructions. These are **input-integrity findings**, not independent mathematical validation. The local Windows directory has not yet been checked.

### 1.2 Native project authority

Repository: `https://github.com/pzychozen/trioctagon-physics`.

Use the owner's actual local checkout, not a guessed Windows path. Record its HEAD and status read-only; if the checkout has unrelated modifications, leave them intact. Use the already established repository packaging/build conventions and preserve existing editions. The originally consulted pinned scientific source commit was `73589d690cc87eec038fdb086d60e18280b5ec02`; recover it or verify its exact relevant blobs. Do not silently replace historical equations with newer source.

Required native sources include:

- `kernel_physics/dynamics.py`, particularly the integer L3 coupling; original fetched blob `4283c9929fa8b0df18234a23ea9adf4ebce98510`.
- `papers/PAPER_B/publication/v0.1.2/PAPER_B_TRIADIC_CHIRALITY_AND_ORIENTATION_GEOMETRY_PUBLICATION_v0.1.2.md`, especially §§3, 6–7, 9 and (25)–(26); original blob `5ea5d3fdd040673778ef9dc1a61f228388434e1f`.
- Paper C v1.0.1, Mathematical Atlas entries 02–03, and the TL3 Vesica-to-3D containment source as listed in `SOURCE_REGISTER.md`.
- `scientific_domains/CORE_GEOMETRY.md`, `LICENSE_SCOPE.md`, `PUBLIC_RELEASE_CONTENT_DISPOSITION_v0.1.md` and the current publication indexes. Their role is to establish scope, rights and release conventions, not to supply Monster theorems.

The integer coupling reduction modulo 2 and tensor attachment are adopted constructions. The native complex nonlinear recurrence is not thereby a binary code or unitary quantum evolution. The historical 24-node geometry, welded three-octagon shell, newly chosen spherical caps and cubical incidence carrier are different objects. Use explicit maps when relating them.

### 1.3 Safe working directory

Create a separate local publication workspace, outside the live kernel and the original saved inputs, for example a new sibling folder `monster_publication_work`. Do not overwrite files in `Desktop\monster`. Extract and run only from copies. Keep immutable `inputs`, disposable `runs`, `audit`, `manuscripts`, and `release_candidate` subdirectories. Record interpreter, dependencies, platform, seeds, command line and source hashes. Do not introduce dependencies into the production `torment` environment; use a dedicated reproduction environment if required.

## 2. Stage A — preserve, reproduce and reconcile

### A1. Inventory and checksum gate

Run the supplied read-only checker from the handoff location:

```powershell
python -B -X utf8 .\verify_inputs.py "C:\Users\Notandi\Desktop\monster"
```

Save stdout as an audit record using a byte-preserving subprocess or equivalent. The checker requires CP17, checks available older archives, reports missing optional copies, verifies present loose files, and compares every CP17 member against the manifest. On mismatch, stop using that conflicting copy, identify the correct source and record the resolution. Never repair the original ZIP or substitute invented files. Check the original sketches included here against their hashes. Create a full source inventory including source path, expected/actual SHA-256, file size, archive membership and release disposition.

### A2. Reproduction gate

Read the original Markdown note and experiment for each checkpoint before running it. Audit path handling, file writes, dynamic imports and any `exec`/code extraction before execution. No run is to import a live repo kernel or change protected files unless a specific approved test requires read-only import. There are 17 separate scientific scripts plus the spherical-figure generator. Read the original dependency graph; do not assume that every experiment is independent. Use the versioned archive inputs named by each script, not later mutable substitutes.

Run CP01–CP17 in order from disposable extracted copies, preserving the original reference JSONs separately. CP01–CP08 print JSON to stdout (see exact commands in each note); CP09–CP17 generally write the named result JSON and may emit progress separately. Use subprocess capture in binary mode on Windows rather than PowerShell's legacy text encoding/redirection. Do not accidentally overwrite the golden result with a fresh run and then compare it to itself. `monster_spherical_figure.py` is a separate figure build, not an independent mathematical test.

Use the Python / NumPy / SciPy / SymPy versions that are actually available and validated. Record `python --version`, executable, platform, package versions, `OPENBLAS_NUM_THREADS=1` and other relevant thread controls. Set fixed seeds where the retained experiments do; keep assertion checking enabled (no `-O`). Use a checkpointed runner so a long or failed calculation does not destroy prior evidence. CP14's earlier interrupted calculation was completed by CP15; CP17's earlier timeout and optimized final calculation are separate historical events, not failures to conceal.

For every run record exit code, elapsed time, stdout/stderr, output bytes, hashes, and exact result comparison against the preserved reference. If Windows or dependency serialization makes byte equality impossible, provide a field-by-field exact semantic comparison (integer/rational results, arrays, distributions, labels, hashes and check counts). Explain all differences; no blanket numerical tolerance for exact algebra. Never alter expected values to make a check pass. Distinguish a new execution from a historical check count and a finite comparison from a proof.

Deliver `REPRODUCTION_REPORT.md`, `RUN_LEDGER.json`, a dependency lock file, retained run logs and a comparison table for all 17 checkpoints. Failures remain visible and block affected claims only.

### A3. Claim ledger and proof audit

Build `CLAIM_LEDGER.csv` or `.json` with one entry per substantive theorem, lemma, obstruction, count or experimental result. Each entry must have an ID; precise statement; definitions and hypotheses; CP file/section/line locator; exact output field or executable function; imported theorem with source locator; proof status; controls; proposed paper and location; later refinement/qualification; reviewer disposition. Use the following classes consistently:

- CLASSICAL: known published result, attributed and sourced.
- DEFINITION/ASSUMPTION: adopted carrier, binary map, interface, phase convention, seed or condition.
- DERIVED: proof of a conditional consequence within the stated model.
- EXACT FINITE: reproducible enumeration/certificate/check; specify what was exhausted.
- SAMPLED: finite selected/random witness, not a general proof.
- OPEN/OBSTRUCTION: unresolved claim, explicit restricted impossibility or counterexample.

Read all source notes, including their limitations. Preserve original files and add an explicit errata/crosswalk rather than silently correcting history. In particular:

1. The equality `360−4·15=300` is an angular numerical identity, whereas `dim Sym²(R²⁴)=300` counts independent tensor coordinates. Do not infer a dimension theorem from a degree count. The 24-label registration and 12+12 decomposition must be justified by their own maps.
2. Code equivalence, automorphism groups, handedness, physical spatial reflections and choices of signed lifts must never be conflated. Check all action directions, inverse conventions, characteristic-two arithmetic, basis/metric normalization, and phase gauges.
3. Check locality theorems against their exact graph, boundary and routing assumptions. In particular distinguish full-port gluing from normal-channel gluing; fixed ports from reconnected ports; complete boundary code from a single observation; invisible states from invisible orientation fields. Distinguish the operator-level commutator from its projected action.
4. Check Griess generator counts and closure by a generation proof, not by multiplying check counts. Verify the complete sparse product normalization from the original source, the named automorphism hypotheses, and the full-algebra equality on a genuine generating set. Class labels must be supported by correct irreducible character and exact trace minus the identity component. Do not infer an entire subgroup's order from a restricted action without its kernel.
5. Separate the 12-bit extraspecial spin indices, 24 binary quotient dimensions, 30 ambient binary coordinates in the three-E8 quadratic space, 15-dimensional singular subspace, and the distinct 15-qubit simulator. A count of 2^15 by itself is not an equivalence of representations.
6. The split extension in CP16 concerns the **restricted** action. CP17's additional outer phase-kernel extension is not proved split. Verify the published stabilizer theorem's hypotheses, local VOA identification and weight-two faithfulness. Do not announce a new VOA existence theorem or a proof of Monster necessity from geometry.
7. Verify that negative controls actually fail for the stated reason; preserve the earlier failed sign conventions, restricted locality obstructions, incompatible lifts, and all qualification text.

For the independent software comparison, attempt a pinned `mmgroup` installation in an isolated environment on the Windows host. Record the exact version/license and its upstream tests; use documented public APIs and a verified basis/sign adapter. Compare selected short-line images, generator actions, orders, characters, triality and conjugacy in the supported odd-modulus representations (state the modulus and any limitations of reducing dyadic rationals). Compare equivalent conjugation or invariant quantities if exact basis interoperability is not possible. Do not force a match by undocumented gauge changes. A discrepancy is a scientific blocker, not a reason to discard the external result. If the package or correspondence is unavailable, report it; obtain separate analytic/code review and label remaining external checks unavailable. An external package check is not a substitute for proof.

## 3. Stage B — literature and attribution audit

Use `SOURCE_REGISTER.md` as a required starting list, not as a finished bibliography. Its reference lines were extracted from the actual archived notes. The original investigation consulted some sources only through abstracts or selected sections. Resolve all source aliases to their exact bibliographic records. For every source record author(s), title, year, journal/book details, DOI or arXiv version, URL, access depth, specific theorem/section/equation/page used, and the claim IDs it supports. For inaccessible primary texts mark the limitation; do not assert a detailed source comparison based only on a search result or abstract.

The main classical authorities are Martin Seysen, *A computer-friendly construction of the monster* (use the exact v5 source employed in the calculations, then check later revisions separately); his 2024 *A fast implementation of the Monster group: The Monster has been tamed* (separate work); Griess and code-loop theory; Hsu and Turyn constructions; the standard Golay, Leech and Conway literature; Hiroki Shimakura, *An E8-approach to the moonshine vertex operator algebra*, JLMS 83(2), 493–516 (2011), DOI `10.1112/jlms/jdq078`; Lam–Sakuma–Yamauchi; FLM; Gannon/Breuer and ATLAS. The precise source locators already recorded in the notes must be retained and checked. In particular use Shimakura's Proposition 2.5, Theorem 2.8, Lemma 4.14, Proposition 4.15, Theorem 4.17 and Corollary 4.18 as applicable; do not use the theorem numbers without verifying their wording and hypotheses in the actual version.

The literature review should investigate whether our specific cube-star/path realization, geometry-registered nearest sextets, local generation theorem, boundary inverse, local rewiring and finite stabilizer crosswalk have appeared in equivalent forms. Search mathematical literature by underlying structure (binary self-dual codes, Turyn gluing, hexacode/MOG, cube flags, code-loop central extensions, normal-port tensor/constraint networks, finite-field inverse problems, lattice isometries, E8 frames) rather than just our terminology. Use citations within each proof, not a generic bibliography appended at the end. Do not describe any result as the first of its kind unless there is a defensible literature basis. Prefer “we give an explicit realization in this registration” to unsupported priority claims.

Deliver `references.bib`, `SOURCE_LEDGER.md/json`, `PRIOR_ART_AND_NOVELTY.md`, a claim-to-source crosswalk and a list of sources excluded with reasons. Quote only short necessary passages from primary sources with attribution and exact locators; paraphrase and derive the rest in our own notation. Do not republish source PDFs, proprietary tables, substantial copyrighted extracts, or copied figures without rights. Public papers and reproductions should cite the scholarly sources rather than this chat as authority for the classical results. Describe AI-assisted computation/drafting accurately in acknowledgments and provenance subject to author approval; AI review is not external peer review.

## 4. Stage C — four proposed manuscripts

This is a proposed division into four complementary papers, not seventeen thin checkpoint papers and not one oversized undifferentiated manuscript. Paper I provides the shared coordinate system. Paper II is an independent branch on networks. Paper III treats the classical Monster representation and registered lifts. Paper IV culminates in the finite three-E8 stabilizer. Every CP must be mapped to at least one paper section, supplementary result or explicit exclusion; avoid duplicating long proofs across papers.

### Paper I — *Chiral Cube Realizations of the Golay Code and Parker Loop*

**Main inputs:** CP01 (cube), CP02 (spherical), CP03 (multiplication), CP06 (selection), CP11 sextet census and CP12 §§1–2 (nearest sextet theorem). Refer to CP08 for the corresponding hexacode transfer only as needed; its network analysis belongs to Paper II.

Proposed section order:

1. Motivation and scope: author sketches, vesica/triangle/octet angular construction, old 15° lattice, exact spherical caps, 24 incidence labels `(j,v)`, antipodal tetrahedral split, explicit adopted registration. Distinguish geometric picture from proof of the Monster's origin.
2. Cube stars and signed shortest antipodal paths; affine Hamming codes, complementary branches, exact classifications, changes from CP01's marked diagonal to CP06's rotation-invariant star/path choices. Distinguish the eight CP01 complementary choices from the two CP06 global orientations.
3. Turyn gluing and its conditional uniqueness/minimum-distance selection. Define the binary field, parity, inner product and complement convention. Derive `K=(L3 mod 2) ⊗ (I+A)`, square zero, rank 8 and image. Explain why three blocks suffice under the adopted construction and why the alternative controls fail. State the classic `[24,12,8]` code result with attribution, not as a newly discovered Golay code.
4. CP06 classification and local/global information: under the exact successive assumptions, 524,880 → 12 → 4 → 2 labelled codes; reproduce the classification or cite its proof with an exact census certificate. Retain the reflection and observation-radius obstructions. Explain whether the proper cube rotations act as spatial or channel permutations in each representation.
5. Occupancy sign `q(x)=wt(x)/4 mod 2`, polarizations, classical Parker factor set, octonion restriction, sign-section choices and the independent-vertex locality obstruction. Demonstrate the actual multiplication and the rotation lift; distinguish algebraic phase from physical frequency.
6. Original six-port partition versus genuine Golay sextet: 3 of 15 versus 15 of 15 unions; CP11 exhaustive 1,771-sextet census and CP12 coset proof of the six-label minimum and four body-diagonal minimizers. Define the three transpositions and preserve both active/passive interpretations. Refer the lattice operations to Paper III and network interface to Paper II.
7. Conclusions and exact limits. Include a concise statement of the construction assumptions and what has not been derived from the continuous kernel.

**Essential figures:** redrawn exact planar/cap registration; oriented cube with eight vertices and 24 labels; complementary star/path masks; old and new port partitions. Build vector figures from equations/data, not manually fitted Paint shapes. Provide labels, reproducible figure code, and caption attribution. Cite the old project geometry for its own verified role; the new cap model remains a conditional choice.

**Acceptance targets:** reproducible code parameters and weight enumerator; all named branch/orbit counts; exact rotation and chirality checks; factor-set and Moufang witnesses; the complete sextet minimality proof and independent finite checks. Do not use angular `300°` as an algebra proof.

### Paper II — *Boundary Reconstruction and Local Reconnection in Cubical Code Networks*

**Main inputs:** CP07 (gluing), CP08 (boundary inverse), CP12 §§4–6 (new interface), CP13 (local rewiring); reuse definitions and sextet result from Paper I. Include CP04's planar/spherical continuation only as a geometric motivation or appendix, not as a demonstrated physical embedding.

Proposed section order:

1. Clearly define a cell, the six normal ports, fixed handedness conventions and allowable rectangular networks. Contrast full-face and normal-channel identification. Explain the original holonomy/rigidity obstruction and parallel-layer condition with exact boundary assumptions.
2. Fixed-port model: prove total dimension `abc+3(ab+bc+ca)+a+b+c−1`, invisible kernel `(a−1)(b−1)(c−1)`, and boundary dimension `4(ab+bc+ca)`. State local extension and infinite-grid results with their quantifiers. Verify the finite rank/census controls.
3. Derive `T_h=P+ω^h J` on the even-parity slopes over F4, the inverse orientations, exact hexacode crosswalk and its weight census. Give the constructive boundary decoder and proof for labelled rectangular regions; preserve the distinction between complete boundary behaviour and a single probe. Report the 12³ example as a finite verification, not the proof of the general statement.
4. Boundary cubic forms, self-duality and Moufang-loop descent: prove well-definedness and exact sign conventions, identify where bipartite gluing enters. Compare the inherited code-loop order to the single-cell Parker loop without calling the general network a Monster group.
5. Reconnected ports: adopt CP12's new interface explicitly, give the even/odd parity transfer and derive `d_new=2N+3S+1`, `d_internal=2N−S+1`, with `N=abc, S=ab+bc+ca`. State local cycle generators and exact inverse limitations for the diagonal field. Retain explicit boundary collisions and the fixed-interface impossibility.
6. CP13 local reversible eight-cell reconnection, complete boundary-equivalence classes of size `4^((a−1)(b−1)(c−1))`, signed exterior weight phase, and the routing-dependent state commutator. Prove the restricted obstruction to universal commutativity. Do not generalize it to arbitrary nonlinear, nonlocal or adaptive routing.
7. Discussion: geometry can support localized state ambiguity and boundary-visible orientation under these model assumptions; it is not evidence that physical space is a cubical network or that the native recurrence implements reconnection. Identify the unresolved geometric packing / dynamics interface.

**Essential figures:** fixed and reconnected cell ports, directed slope transfer, one boundary-reconstruction step, an eight-cell invisible mode and overlapping-operation residual cycle. Include algorithms/pseudocode and explicit small counterexample data. Prefer general proofs plus exact finite check tables to repetitive large-size demonstrations.

**Acceptance targets:** general dimension and inverse proofs, exact interface distinctions, reconstruction of all small assignments, independent boundary-code computations and proof of the stated reconnection equivalence and phase descent. Recheck the limits of the infinite-lattice statement separately from the finite box.

### Paper III — *Geometry-Registered Generators and Symmetries of the Griess Algebra*

**Main inputs:** CP04 (Griess), CP05 (extraspecial), CP09 (symmetry lift), CP10 (triality), CP11 (conjugacy), CP12 §3 (four lattice maps), CP14 §§1–4 (nearest lifts). CP06 and Paper I supply the retained code and coordinates. CP14's three-E8 frame analysis is developed in Paper IV.

Proposed section order:

1. Established classical Griess/Leech construction and precise normalization from Seysen. Derive the Leech minimal-vector registration, including norm and antipodal checks; distinguish the original 196,560 vectors, 98,280 lines, 4,096-dimensional spin space and the three Griess sectors `300+98,280+98,304=196,884`.
2. Truncated-cube graph and local algebra generation: 36 edges, 300-dimensional symmetric sector under `A*B=2(AB+BA)`, 852-dimensional closed sector and three-way products; verify the graph-independent connectedness result as a negative control against exceptional-geometry claims. Include the 924-dimensional slice if CP05's proof and evidence support it.
3. Extraspecial quotient and signed translations, full six sector products, generation by 72 local elements plus a distributed tensor seed. Prove the generation statement using the explicit Fourier extraction and compare with the localized-seed obstruction. Do not claim minimality. Give all scale and sign conventions.
4. Hexacode lift classification (2,160 abstract additive symbol-monomial symmetries, 144 eligible symbol actions, 576 binary lifts, 24 spatial rotations; verify count and category definitions), quadratic phase lift and the restricted nonsplitting/phase-convention obstruction. Present the contradiction certificate. Clearly distinguish this 576-group lift problem from the later three-E8 stabilizer extension.
5. Classical triality in the retained coordinate/sign convention, exact 3A/3B/3C character comparison, `C3×C3` subgroup, explicit additional generators via M24 and a sextet operation. Separate direct finite verification from reliance on imported group maximality theorems; the full Monster is not enumerated. State the exact generation theorem and its prerequisites rather than claiming independent discovery of Monster multiplication.
6. Explicit conjugacy `c=q^{-1}ba^{-1}τξ^{-1}` and verification of `cτc^{-1}=g` and reverse action on a justified generating set. Record the normalizer obstruction and why the conjugator must leave it; specify representation of every factor, multiplication order, gauge, inputs, and failure controls. Do not imply the conjugator is already expanded in the earlier 33-generator list if not shown.
7. Four nearest-sextet `O_d` operators and their spin/Griess lifts, the exact groups generated and the obstruction from preserving the three eight-coordinate blocks. Separate the lattice order, lifted order, and restricted group. Use Paper I's proof of nearest sextets rather than repeat it.
8. Limitations and what the geometry contributes: coordinate registration, local generators, selected transformation witnesses and obstructions. Classical algebra, representation and extra nonmonomial operations are imported.

**Essential figures/tables:** 24-label truncated-cube adjacency; exact algebra block diagram and six products; sign/phase lift chain; triality eigen/trace sectors; explicit conjugator word; four nearest-sextet registrations and group-order table with clear action domains.

**Acceptance targets:** source-normalization audit, exact sparse product and automorphism checks (specified subsets versus complete checks), class values 782/53/−1 on degree 196,883, correctly supported group orders, explicit forward and reverse conjugacy and validated finite generators. Independent reviewer must inspect the proof connecting verification on the chosen generating set to equality on the full algebra. Perform the `mmgroup` comparison where possible as specified in A3.

### Paper IV — *Three-E8 Stabilizers, Recovered Binary Geometry, and the Full Phase Kernel*

**Main inputs:** CP14 §§5–7, CP15 (frame order), CP16 (Shimakura), CP17 (phase kernel). Paper III supplies the registered Griess action, 35-generator set and classical lifts. The restricted group calculation must be described at its actual CP15/CP16 status; CP17 provides the additional full-action kernel and theorem-dependent upper bound.

Proposed section order:

1. Three mutually annihilating 156-dimensional local algebras, their identity decomposition, exact joint multiplication eigenspaces and 1,488 local axes. State whether each identification is finite algebraic or relies on classical VOA structure. No cosmological inference from `e1+e2+e3=1`.
2. Exact stabilizer-chain calculation and finite projective geometry: `1488=3·31·16`, 31 bundles, the 155 lines and addition on `F2^5`, associativity checks, quotient action and 20-dimensional kernel. Explain how the incidence is recovered, not selected from the numerical factorization.
3. CP16 actual ten-dimensional quadratic-space crosswalk, `q(x,y)=x·y`, 496 nonsingular vectors per channel, common `D`, alternating `E_j` and exact gauge giving `E1+E2+E3=0`. Derive and prove the split restricted group `(C2)^20 ⋊ (GL(5,2)×S3)` and its order `62,910,533,468,160`. Explicitly identify the proof of containment and equality and distinguish the complement's existence from an explicit word construction.
4. Shimakura comparison: the classical maximal singular subspace `S={((x1,y),(x2,y),(x1+x2,y))}` of dimension 15 and its 32,768 labels; minimum-weight condition, published conditional uniqueness result, exact weight census and weight-two dimensions. Distinguish the original 24-coordinate code from the separate 30-dimensional ambient binary space. Verify the actual source equations and theorem hypotheses. State exactly what is an explicit finite isomorphism and what is a dimension/VOA crosswalk.
5. CP17: construct `K0`, `K1=τK0τ^{-1}`, ranks 13 and 13 with intersection dimension 11. Give the actual 15 generating signed actions, relations, joint eigenbasis and rank proof. Identify `K ≅ (C2)^15` and the character formula `(-1)^(u·x1+v·x2+w·y)` in the recovered coordinates. Show the explicit intertwiner and grading covariance, not only the dimension census.
6. Verify the 1/93/23,808/8,866 grading distribution with dimensions 468/64/8/0, and the 1,488 2A + 31,279 2B nonidentity involutions using the correct Monster character and exact traces. Prove the axis-to-involution correspondence and equivariance. Establish the extension `1→(C2)^15→H→H_res→1` with exact order `2,061,452,360,684,666,880 = 2^46·3^3·5·7·31`, explicitly conditional on the published classical identification and stabilizer upper bound. The outer splitting is not asserted.
7. A short separate appendix (or separately scoped accompanying technical note) preserving CP16's executable 15-qubit stabilizer example: fifteen commuting generators, five GHZ triples in the transformed basis, 35 Clifford realizations, compensated shear condition and isolated-shear negative control. Clearly state that the stabilized space is one-dimensional (not 15 logical qubits), the Clifford example is not the full Griess action and does not implement the native nonlinear dynamics. No speedup, universal gate set or physical claim. This appendix is the handoff bridge to quantum-kernel research, not an additional Monster theorem.
8. Final synthesis: what has been constructed, why the constraints select a unique classical construction under Shimakura's hypotheses, and which assumptions remain independently adopted. Preserve the original why-exists question as open beyond those hypotheses.

**Essential figures/tables:** three block/axis partitions, recovered projective incidence, paired Witt basis, singular-subspace/phase character diagrams, weight-two and class census, exact sequence. Include reproducible generator definitions and binary label data in supplement.

**Acceptance targets:** exact restricted order and quotient kernel, explicit coordinate crosswalk, 35 generator actions, CP17 full signed-action relations and character correspondence, correctly qualified theorem-dependent full stabilizer identification, independent review of the 2^15 kernel and VOA hypothesis chain. Preserve the 15-qubit example without promoting it to a working quantum kernel.

## 5. Stage D — paper preparation and independent scientific review

Use a common notation sheet, consistent indexing (0-based code indices versus mathematical labels), sign/metric conventions, and a dependency graph. Produce a standalone abstract, introduction, definitions, theorem/proof statements, finite verification details, limitations, references, and reproducibility section for each paper. Mark as preprint/research manuscript, version v0.1 (proposed). Provide a short series overview: original geometric question, exact conditional chain, separate network branch, what is new to the project versus classical mathematics, and explicit open questions. Each paper should be readable without opening all seventeen notes; link the common reproducibility archive for full details.

Use the current project manuscript/build convention (LaTeX/Pandoc/Tectonic or another already validated local toolchain). Do not choose a new publishing stack unless necessary. Compile offline from a controlled cache, save build commands/logs, check PDF text extraction, equations, tables, Unicode, bibliography resolution, figure labels, page breaks and hyperlinks. Visually review every page; include source/figure scripts, actual generated assets and a PDF hash. The build must not secretly run scientific experiments; regenerate evidence and figures separately under recorded commands. Keep scientific manuscript revisions and publication artifact versions separately identified.

Deliver a complete review candidate: four manuscripts in editable source and PDF, all source/claim/reproduction ledgers, proposed release allowlist, overview and a short decision list. Send individual paper packets to GPT and Claude for actual independent mathematical critique. Include primary references and exact dependencies so reviewers do not have to trust the narrative. Give reviewers enough material to challenge proof gaps, source use and novelty rather than merely approve the prose. Record reviewer identities/roles accurately; AI-assisted critique is not independent human peer review. Where available, ask a qualified independent mathematician to review the principal new claims. Human review availability is not assumed and an open preprint may be published at its actual review status after owner approval.

The review order is I → II and III → IV; II and III can proceed separately once I's definitions are fixed. Resolve comments in a tracked issue/errata ledger. Every accepted claim needs the correct proof status; unresolved blockers must be removed from the asserted theorem list or explicitly retained as open. Rebuild revised PDFs, recheck references/claims/equations and reproducibility of affected results; obtain approval on exact final bytes, not an earlier draft. Freeze final checksums and candidate allowlist. No repeated speculative extensions while waiting on review.

## 6. Stage E — repository and Zenodo publication

### E1. Repository layout (proposed; reconcile with actual current conventions)

```text
trioctagon-physics/
  papers/MONSTER_GEOMETRIC_SERIES/
    README.md
    PAPER_I_CHIRAL_CUBE_GOLAY/publication/v0.1/...
    PAPER_II_CUBICAL_BOUNDARY_NETWORKS/publication/v0.1/...
    PAPER_III_GRIESS_GENERATORS/publication/v0.1/...
    PAPER_IV_THREE_E8_PHASE_KERNEL/publication/v0.1/...
  research/monster_geometry/
    README.md
    provenance/  # verified public source inventory, claim map, dispositions
    reproducibility/  # approved scripts, evidence and exact input archive or links
    reviews/  # authorized review dispositions and verification records
```

This is a new bounded research lane. Do not merge into the existing core mathematics, rewrite Papers A–F, change `kernel_physics`, public API, runtime/packaging, SRG, TORMENT or other projects. Use the existing repo indexing style and minimal necessary README/series index links. Preserve all predecessor editions and historical manifests. Do not republish arbitrary files from the desktop or full conversation; use an explicit owner-approved allowlist.

For the public supplement, prefer a single verified cumulative checkpoint archive with a clear reader's guide rather than sixteen redundant ZIPs. Preserve the historical archives offline and document exact identities. If inspection reveals material not cleared for redistribution, preserve the original privately, publish an explicitly documented derivative with its own checksum and source map, and distinguish its reproducibility status. No edits to frozen notes or old results. Add safe relative-path run instructions, dependency versions and public reproduction logs. Check for private material, credentials, personal filesystem inventories and third-party rights. Never publish passwords/tokens or private chat material. No blanket Apache-2.0 grant: the actual repository `LICENSE_SCOPE.md` explicitly excludes scientific manuscripts, research data, figures and other evidence from its software license. Obtain owner approval for the papers/data and code licenses separately; record licensing per artifact and in Zenodo metadata. Preserve third-party notices and check the exact software version's license where redistribution occurs.

### E2. DOI strategy

**Recommendation:** four linked article/preprint records, each with a version-specific DOI, and one common reproducibility supplement record (data/software as appropriate). This lets people cite the network mathematics independently of the Monster representation and avoids duplicating the 17-checkpoint archive in every deposit. A single collection deposit with all four papers is a simpler alternative if the owner prefers fewer records. This plan proposes the former; do not create duplicate Zenodo records for the same object. Confirm author, affiliation/ORCID if genuinely available, resource type, version and license with the owner. No invented institutional affiliation, external endorsements or peer-review claim.

Use the current official Zenodo documentation listed in `SOURCE_REGISTER.md`. Prepare drafts and reserve version DOIs **before the final build** if they will appear in the PDFs. Link papers to the common supplement and prior TriOctagon records using verified DOIs and appropriate related-identifier relations. A DOI identifies a deposited object; do not use a different existing paper's DOI as this deposit's identifier. Use stable repository-relative paths and release-version links. Do not put a self-referential Git commit hash in the files that determine that commit. Record the final commit in the external release receipt/metadata after commit.

### E3. Final approval and operator publication

Codex prepares exact candidate contents, `PUBLICATION_ALLOWLIST.txt`, `SHA256SUMS.txt`, `PUBLICATION_MANIFEST.json`, license/privacy disposition, metadata drafts and release instructions. Provide the actual source changes and final PDFs to the owner and scientific lead. Report differences from the original CPs. **Do not stage, commit, push, tag, rewrite history or upload/publish to Zenodo on Codex's own authority.** Maintain the established owner-operated Git workflow. Owner can execute the bounded, reviewed release commands. Access to Zenodo credentials is not assumed; use the owner's authenticated interface or approved authorized workflow. No secrets in scripts, logs, manuscripts or repository.

After approval, owner/operator performs one scoped Git commit to main (or the repo's approved release branch/merge workflow) of the final allowlist. Verify clean intended diff, remote repository and exact commit. Create an appropriate release/tag only if authorized by the owner and consistent with current release conventions. Upload the identical approved PDFs, supplement and metadata to the corresponding Zenodo drafts; preview each, check all related identifiers and files, then publish. Treat published files as immutable versioned outputs; if a correction is needed use a clearly documented new version, not silent replacement. Verify actual DOI resolution and publicly downloadable file hashes, compare against the GitHub candidate hashes, and record version DOI plus concept DOI where available. Do not mark publication complete while draft, upload, DOI resolution or byte verification is pending.

Deliver `PUBLICATION_RECEIPT.md/json` with actual commit, approved file list, remote verification, each published Zenodo record ID and DOI, hashes, final dates, license, review status and any remaining issue. Do not invent publication receipts or copy prior project DOIs without checking. The operator's final confirmation marks the Monster publication lane closed.

## 7. Stage F — separate quantum-kernel handoff, not implementation yet

After paper acceptance and release closeout, prepare a small `QUANTUM_KERNEL_QK0_HANDOFF.md` that identifies the exact usable outputs from CP16–17 and the accepted native TriOctagon equations. This is not authorization to implement the quantum kernel during the publication task.

The recommended starting point is the native `kernel_physics` mathematics (Paper A recurrence, Paper B tangent/chirality, balanced/transverse decomposition, previously verified Hamiltonian/phase bridge). Keep the existing working kernel immutable as the classical reference. Use a new isolated research package. Reuse the verified binary code/phase constraints and 15-qubit simulator as optional finite reference tests rather than claiming the Monster itself is the quantum kernel.

QK0 must distinguish three targets: (1) reversible finite-field/Clifford operators already obtained; (2) genuinely unitary evolution under a specified Hermitian generator, potentially on a restricted invariant sector; (3) numerical emulation of the native complex nonlinear recurrence. The nonlinear radial update, dissipative behavior or normalization cannot generally be represented by a single linear unitary gate on arbitrary amplitude-encoded states. Establish exactly what can be carried over; consider reversible discretized computation with ancillas, or a justified unitary/Hamiltonian parent only where hypotheses permit. Record approximation error, unitarity/reversibility tests, required qubits/gates, domain and baseline comparisons. Do not claim quantum advantage from an efficiently classically simulable Clifford construction. Do not alter the continuous model just to make it fit a quantum simulator.

First new work order after this publication should define the operator-level encoding and prove/test the smallest meaningful native example against the unchanged classical reference. Do not start with the full Monster, a large new kernel, hardware deployment, a new memory engine or a claim of universal quantum computing. Use the recovered phase relations if they actually help. The owner will decide the implementation direction after this separate specification.

## 8. Required closeout and current authorized first action

Start now with A1, A2, A3 and B: input verification, reproducible calculations, claim audit and primary-source review. Then prepare the four-paper draft set in the proposed order. Report significant findings/blockers at the review boundary, not every trivial execution. Work is complete only when all 17 CPs are accounted for, every published claim has a traceable proof/evidence/source status, the exact public artifacts are approved and verified on both GitHub and Zenodo, and a clean handoff for QK0 exists.

The investigation is extensive but bounded. **Do not turn this work order into another open-ended Monster investigation.** The objective is to make the existing results publishable, attributable and reproducible, then move to quantum-kernel research with a well-defined starting point.
