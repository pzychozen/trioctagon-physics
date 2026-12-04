# Monster research — checkpoint 15
## Completed restriction-group order and recovered five-dimensional quotient

4 December 2026 · exact finite mathematics · continuation of checkpoint 14

**Result.** The CP14 restriction group after adjoining classical triality has exact order

\[
62,910,533,468,160=2^{31}3^3\cdot5\cdot7\cdot31.
\]

This is the image on the 468-dimensional direct sum of the three local 156-dimensional algebras, not the order of the subgroup acting on the entire Griess algebra. In addition to completing the pending calculation, we identify the permutation quotient and its kernel explicitly. There is an exact sequence

\[
1\longrightarrow (C_2)^{20}\longrightarrow H\longrightarrow
\mathrm{GL}(5,2)\times S_3\longrightarrow1.
\]

The splitting of this sequence has not been determined. The result concerns the specific generators and registrations from CP14. It is conditional on CP14's classical Griess construction and does not establish a new Monster existence proof, physical interpretation, or a derivation from continuous TriOctagon dynamics.

## 1. Retained construction

The standalone executable reads the exact CP09, CP10, CP12 and CP14 JSON files. It reconstructs the same 4,096-word Golay code, integral Leech basis and 98,280 short lines as CP14. It retains the four corrected signed lifts recorded there, checks their quotient maps against the lattice matrices, checks their signed cube identity, and verifies the local sign gauges reconstructed from their recorded bases. It does not choose new spin phases or run the full 4,096-dimensional spin calculations again.

As in CP14, the 468-dimensional restricted algebra has 108 symmetric-matrix coordinates and 360 short-line coordinates. Its 1,488 explicitly specified idempotents consist of 240 root-type and 256 character-type idempotents in each of three blocks. Exact reconstruction verifies their distinctness and span (root differences span the short-line part; the rank-one matrix parts span the 108 matrix coordinates). All 35 specified generators act by permutations of these vectors: four nearest-sextet lifts, six coordinate lifts, twenty-four extraspecial generators, and the classical triality operator. Their action is faithful on the image of the restriction because the vectors span the restricted algebra. It need not be faithful on the original full subgroup.

## 2. Exact order calculation

The CP14 attempted general-purpose deterministic stabilizer calculation was incomplete. The replacement uses an array-based deterministic Schreier–Sims procedure. A permutation is an integer array, and composition is array indexing. For each base point b_i, the candidate strong generators fixing all preceding base points build an orbit and actual transversal representatives u_x. The Schreier element for g and x is u_(g x)^(-1) g u_x. Sift these elements through subsequent candidate transversals; add any nonidentity residue as a strong generator, extending the base when necessary. Each new element is a word in preceding generators and lies in the original group. Once every Schreier element sifts to identity and the pointwise stabilizer of the entire base is trivial, the chain is complete by Schreier's lemma. Its orbit-size product is the exact order. This is not a random estimate or a mere product of guessed factors.

| Action | Order | Complete final Schreier tests |
|---|---:|---:|
| Before triality | 7,247,757,312 | 31,628 |
| With triality | 62,910,533,468,160 | 95,874 |
| Combined action on axes and quotient blocks | 62,910,533,468,160 | 11,023 |

The pre-triality order independently recovers CP14's reported SymPy result. For the post-triality action, the 12-point base is `[0,112,4,2,8,16,12,500,20,608,496,504]` (zero-based axis labels). Its orbit sizes are

```
1488, 240, 112, 4, 24, 2, 2, 32, 2, 8, 4, 2
```

Their product is the asserted order. The initial orbit is the entire set of 1,488 idempotents. Triality enlarges the image by index 8,680. The alternate combined action gives the same order using a different base.

## 3. A recovered internal organization: 3 × 31 × 16

From the complete point stabilizer and its suborbits, compute the invariant block systems using SymPy's deterministic minimal-block procedure. Verify invariance explicitly on every input generator. Apart from singleton and whole-set systems, the resulting systems have three, thirty-one and ninety-three parts. The three-part system is the original three channels up to relabeling. Each 31-part group contains 48 idempotents. Its intersection with each of the three channels contains 16. The 93-part system is exactly the common refinement of the 3- and 31-part systems (all 93 intersections are nonempty). Thus

\[
1488=3\cdot31\cdot16=3(2^5-1)2^4.
\]

| Number of blocks | Idempotents per block | Exact quotient order |
|---:|---:|---:|
| 3 | 496 | 6 |
| 31 | 48 | 9,999,360 |
| 93 | 16 | 59,996,160 |

The 93-block quotient embeds into the direct product of the three-block and 31-block quotients. Its order equals their product, so it is exactly their direct product. The three-block action is the full S3.

## 4. Recovering the geometry of the 31-point action

The group acting on the 31 bundles partitions the 4,495 unordered triples of bundle labels into two orbits, of sizes 155 and 4,340. The smaller orbit is a Steiner triple system: each of the 465 unordered pairs occurs in exactly one triple. Its lines are stored in the results JSON.

Add a new zero symbol. For distinct nonzero points x,y, define x+y as the third point of their unique line; define x+x=0 and 0+x=x. Commutativity and all 32^3 associativity identities are checked exactly. This makes the 32 symbols an elementary abelian group, equivalently a five-dimensional vector space over F2. The executable identifies an explicit basis and all binary coordinates, checks all 1,024 sums in those coordinates, and checks the linearity of all 35 generator actions. The 31-point quotient is therefore a subgroup of GL(5,2). Its independently computed order equals

\[
|\mathrm{GL}(5,2)|=(32-1)(32-2)(32-4)(32-8)(32-16)=9,999,360.
\]

Consequently it is the entire GL(5,2), not just a group with the same number of elements. The recovered points and lines are the projective geometry PG(4,2), using the usual identification of nonzero binary vectors with projective points. This establishes an actual structure in the computed permutation action. It is not evidence that the native physical geometry has five spatial dimensions.

## 5. The invisible kernel of the quotient

Use the combined faithful action on all 93 refined blocks and the 1,488 axes, placing the complete six-point quotient base first. The pointwise stabilizer of that prefix is exactly the kernel of the action on the 93 blocks. The corresponding strong generators give an explicit generating set of 32 permutations, with some redundancy. They all square to identity, and all 496 unordered generator pairs commute. The kernel's own exact chain has order 1,048,576 = 2^20. Therefore the kernel is elementary abelian of rank 20, not merely an unspecified 2-group of that order. Together with the quotient computation this proves the exact sequence in the opening statement. No split semidirect product is claimed.

These 20 binary degrees of freedom are invisible to the coarse 93-block action, not to the complete 1,488-axis action. They should not be identified with CP13's internal rewiring modes without another explicit map. This is an analogy between two levels of mathematical description, not a proved equivalence.

## 6. Relation to established work and stopping point

Hiroki Shimakura's 2011 article, *An E8-approach to the moonshine vertex operator algebra*, starts from the tensor product of three copies of the lattice-type VOA associated with sqrt(2)E8 and studies its stabilizer via binary quadratic spaces. This is especially relevant to the three E8-related local algebras retained here. The published abstract was consulted: https://doi.org/10.1112/jlms/jdq078 (preprint https://arxiv.org/abs/1009.4752). We have not audited the full theorem, established that our exact registered subgroup is that full stabilizer or identified its full-action kernel. The established three-E8 approach is a reason to compare our construction carefully with known mathematics before making any novelty claims, not a reason to infer such claims from matching group orders.

The original question has two levels. Within the classical construction we now have a geometric registration, explicit generators, restricted selection theorems, negative controls and the completed CP14 calculation. An unconditional answer to why the Monster must exist, or why the native TriOctagon recurrence should force its binary gluing and multiplication assumptions, is still absent. This is a natural checkpoint for independent review and consolidation rather than an open-ended continuation through all related algebraic structures. The next *bounded* task, if authorized, would be a source-level comparison to the known three-E8 approach and a test of which extra assumptions are essential. CP14's frame obstruction remains valid; this checkpoint does not remove it or claim the full Monster order for the restricted group.

## 7. Reproduction

Run `python -B monster_frame_order_experiment.py` in the extracted archive with NumPy, SciPy and SymPy available. The program reconstructs the permutations, computes both exact chains and the quotient and kernel, and writes `monster_frame_order_results.json`. The algorithm is deterministic; no probabilistic group order test is used. The results include input hashes, generator hash, block assignments, line incidence and binary coordinates, and stabilizer-chain data. The new script reuses the classical algebra and signed registrations from CP14 rather than independently reviewing all fourteen preceding investigations. No source repository was modified. Mathematical novelty, external independent review and the full subgroup order remain outstanding.
