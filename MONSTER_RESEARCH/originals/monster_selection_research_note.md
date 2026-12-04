# Monster research — checkpoint 06
## Geometric selection, native integer coupling, and local versus global chirality

3 December 2026 · exploratory mathematics · continuation of checkpoint 05

**Result.** The previously selected cube diagonal was not necessary. Using all cube vertex neighbourhoods for one code and all shortest antipodal paths of a chosen handedness for the other produces a Golay registration invariant under all 24 proper cube rotations. The two vertex-parity tetrahedra now give actual complementary Golay dodecads. A binary tensor operator using the native integer triad Laplacian gives the entire eight-dimensional moving sector. We derive a complete classification under a declared global channel cycle and its spatial symmetry refinements. We also establish a locality obstruction: on the retained truncated-cube graph, the two untwisted star/path codes have identical admissible local patterns through graph radius three, while radius four suffices to distinguish them.

This addresses the explanatory target of checkpoint 05. The full classical triality sign dictionary is deferred. The binary reduction, attachment to the cube carrier and global chiral path constraints are additional mathematical choices, not consequences of the full native nonlinear recurrence. No repository files were changed.

## 1. Geometry before coding

Retain the eight cube vertices V = F2^3 and 24 incidence coordinates (i,v), indexed 8i+v, i=0,1,2. These are independent binary labels, not 24 physical spatial directions. The spherical/truncated-cube carrier and label registration of checkpoints 01–05 are unchanged.

The previous moving code C_aff consisted of affine Boolean functions on V. It was paired with a complementary code obtained by choosing one body diagonal and handedness. Those eight choices preserve six proper cube rotations each. That statement applies to the affine-moving family, not all Golay registrations on these labels.

Define the closed neighbourhood of u as S(u) = {u,u+e0,u+e1,u+e2}. Let A be the cube adjacency matrix over F2 and B=I+A. The columns of B are the eight star masks, and C_star=im B. With X_j the commuting bit-flip matrices, A=X_0+X_1+X_2 and A^2=I over F2. Thus B^2=0. Since B is symmetric, rank is at most four; exact elimination gives rank four (reduced basis masks 113,178,212,232). Consequently ker B=im B. The columns have weight four, and pairwise intersections have even cardinality, so C_star is doubly even and self-dual.

For a starting vertex u and permutation p of the three axes, the shortest antipodal path visits

    u, u+e_p0, u+e_p0+e_p1, u+(1,1,1).

In the retained checkpoint-01 convention, use the 0/1 coordinate embedding for the determinant sign of the ordered displacements:

    chi(u,p) = sgn(p) (-1)^|u|.

The later spherical-arc embedding x_j=1−2u_j reverses ambient orientation, so its raw displacement determinant has the opposite sign; the sign names here retain checkpoint 01. Reversing the traversal reverses the order and all three vectors, leaving the sign unchanged. Proper rotations preserve the sign and improper isometries reverse it. There are twelve distinct four-vertex supports of each sign, from 48 directed paths modulo reversal. Let D_+ and D_- be their respective binary spans. No single diagonal or subset of the paths is chosen.

Exact enumeration establishes that each span is four-dimensional, self-dual, and doubly even, with weight distribution 1+14z^4+z^8. C_star and both D signs are different labelled instances of the extended Hamming code. All masks and bases are given in the JSON. Let t=105 denote the even-parity tetrahedron, and 1 the all-one word. The intersections are

    C_star ∩ D_+ = C_star ∩ D_- = {0,1},
    D_+ ∩ D_- = {0,t,t+1,1}.

Both D signs contain the two tetrahedral masks. C_star does not. The affine code contains the six square-face masks, six diagonal rectangles and two tetrahedra. C_star contains the eight stars and six diagonal rectangles. D_h contains the twelve paths of sign h and the two tetrahedra. These are exact support descriptions.

## 2. A native integer operator supplies the moving sector

The actual native coupling matrix in `kernel_physics/dynamics.py` is

    L3 = [[-2,1,1],[1,-2,1],[1,1,-2]].

Source pinned at repository tree `73589d690cc87eec038fdb086d60e18280b5ec02`, blob `4283c9929fa8b0df18234a23ea9adf4ebce98510`. Paper B v0.1.2 §9 equations (25)–(26) also specifies the balanced/transverse decomposition and channel permutation covariance, with equal fixed channel parameters sufficient for full permutation symmetry.

**New attachment:** reduce the integer entries of L3 modulo two and place a binary triple at each cube vertex. This is a valid finite-field reduction of an integer matrix; it is not a reduction of arbitrary complex amplitudes, the full nonlinear recurrence or its phase dynamics. Let J3 be the all-one matrix. Then P=L3 mod 2=I3+J3, with P^2=P and rank two. Its image consists of even triples and its kernel of balanced triples. Its complementary projector is J3.

Tensor it with the cube closed-neighbourhood operator B:

    K = (L3 mod 2) ⊗ (I+A).

K is symmetric, K^2=0, and rank K=2×4=8. Its 24 columns are exactly the 24 two-channel star masks: repeat one star in any two channels. Thus

    U = im K = {(a,b,a+b): a,b in C_star},
    ker K = U^perp = {(r+a,r+b,r): r in F2^8, a,b in C_star}.

The kernel identity follows because K annihilates a triple precisely when B annihilates all pairwise block differences, equivalently when the blocks lie in the same coset modulo C_star. The explicit list has 65,536 words, matching nullity 16. Every listed word was independently evaluated against K. This is a constructive recovery of the local pair-repetition sector from the exact integer coupling and a geometric adjacency, within the new binary attachment. It does not assume the affine moving code or import a 24-bit generator matrix.

## 3. Global completion with one chiral path family

For a triple w, let Sigma(w)=w0+w1+w2. Require

    K w = 0,
    <Sigma(w), p> = 0 for every shortest-path mask p of handedness h.

The second requirement says Sigma(w) belongs to D_h^perp=D_h. Therefore the admitted code is

    G_h = {(a+c,b+c,a+b+c): a,b in C_star, c in D_h}.

Equivalently it is generated by the columns of K and the twelve repeated path masks (p,p,p). The two sectors are orthogonal; their dimensions eight and four add to twelve. The moving generators have weight eight; the fixed generators weight twelve. Each sector is doubly even, so their direct sum is doubly even and self-dual. Complementarity excludes weight four: a word with only one nonzero block must belong to C_star∩D_h and so is all-one of weight eight; if exactly two blocks are nonzero they both lie in C_star and have total weight at least eight; if three blocks are nonzero they each have even weight and the doubly-even total is at least eight. Weight eight occurs among the moving generators. Thus G_h is an extended binary Golay code, whose abstract equivalence class and Turyn construction are classical.

Two independent construction routes are executed for both signs: generator closure, and filtering all 65,536 kernel patterns by the twelve path parity constraints. The 4,096-word sets coincide exactly. A single two-channel star seed and single three-channel path seed also generate these spaces through their geometric orbits (24 and 12 masks, ranks 8 and 4). The construction of the supports did not fit to the Monster's dimension or optimize the supports against a target weight histogram.

Controls: C_star used in both roles, or D_+ used in both roles, produces 42 weight-four words. Including both path handedness families yields a fourteen-dimensional code that fails self-orthogonality. The intersection of the two G signs has dimension ten. Hence local geometry and unconstrained superposition are not sufficient to select the required code.

### 3.1 The tetrahedral 12+12 decomposition

The repeated parity tetrahedron was not a Golay dodecad in checkpoint 01's affine-moving registration. Now both (t,t,t) and (t+1,t+1,t+1) are genuine disjoint complementary weight-twelve codewords. The three eight-coordinate axis blocks remain octads. Each octad intersects each of these dodecads in four entries. This is simultaneous 3×8 and 12+12 code structure in the actual registered Golay code, not just a partition of indices. The symmetric-square dimension still decomposes as 78+144+78=300. This does not identify angle units with dimensions or prove a forced Griess multiplication.

## 4. Exhaust all codes respecting a declared channel cycle

We now classify every *labelled* binary self-dual doubly-even code of length 24 and minimum weight at least eight invariant under the fixed global channel cycle R:(w0,w1,w2)→(w2,w0,w1). This has eight cycles of length three. It is not the spatial rotation that also moves vertices, and neither is automatically the Monster's classical triality.

### 4.1 Fixed and moving theorem

Over F2, I+R+R^2 is an orthogonal projector onto balanced triples (d,d,d), and its complement projects onto even triples. An R-invariant code is stable under the projectors. If it is self-dual, each summand is self-dual in its own nondegenerate ambient space, of dimensions eight and sixteen. Thus its fixed part is a binary self-dual length-eight Type-II code D (tripling weight preserves divisibility by four), of dimension four. Its moving part is a Hermitian self-dual dimension-four code H on eight coordinates over F4. The explicit field-to-triple encoding is

| Field element | Three bits |
|---|---|
| 0 | 000 |
| 1 | 011 |
| omega | 101 |
| omega^2 | 110 |

where omega^2+omega+1=0. R multiplies by omega; the global swap of channels 1 and 2 is field conjugation. The local binary dot product is Tr(x conjugate(y)), checked on all sixteen pairs. F4-linearity converts trace orthogonality into Hermitian orthogonality. Conversely such D and H yield a self-dual doubly-even binary code: Hermitian isotropy implies even field support weight, and each nonzero even triple has weight two.

The distance requirement implies minimum field weight four in H. If s is the support of a moving word, the corresponding mixed binary word has weight

    3|d| + 2|s| - 4|d ∩ s|.

For d of weight zero or eight this is at least eight except at the zero word. For |d|=4 a forbidden weight-four word occurs exactly when s=d. Hence the two weight-four support families must be disjoint. The script checks the mixed identity for all 4,096 decomposed words in one representative and supplies weight-four witnesses for all 660 noncomplementary binary pairs below.

### 4.2 Complete Hermitian census by proof and finite witnesses

There are exactly 30 labelled binary Type-II length-eight codes. Enumerating all triples of weight-four words orthogonal to one another and independent with all-one gives 6,720 basis triples and the 30 distinct codes. Independently all 8! permutations of the affine code recover the same set. Each has exactly eight complementary codes; the script constructs every one of the 240 ordered pairs, enumerates all 983,040 resulting codeword instances, and checks each weight distribution and basis orthogonality.

For any such C, extend scalars to C_4={a+omega b:a,b in C}. It is Hermitian self-dual of minimum field weight four, and its weight-four supports are exactly the fourteen of C, since support(a+omega b)=support(a)∪support(b). Coordinatewise multiplication by nonzero field elements omega^f_v preserves those supports and the Hermitian form. A diagonal phase preserving C_4 must be constant on every weight-four support: the subspace supported within a given weight-four set is one-dimensional, since otherwise a linear combination could cancel a coordinate to produce a forbidden smaller word. The weight-four supports cover every coordinate pair (directly for the affine code, then for its relabelings). Thus the only diagonal stabilizer is the uniform phase. There are 3^7 distinct normalized relative phase fields for every C. The different 30 support systems give different codes. The script constructs all 65,610 canonical reduced-row-echelon generator matrices of these twists and checks distinctness.

For completeness, count all labelled Hermitian self-dual spaces in F4^(2m). The number of nonzero isotropic vectors is (4^(2m)+2^(2m))/2−1, since a vector has zero norm iff its support weight is even. Each line has three nonzero vectors; a maximal isotropic space contains (4^m−1)/3 lines. The quotient of an isotropic line's orthogonal complement by the line is a nondegenerate Hermitian space of dimension 2m−2. Nondegenerate Hermitian forms over F4 are equivalent in each dimension by orthogonalization: if all vector norms were zero, polarization using all field scalars would force the form zero; otherwise split off a norm-one vector and proceed inductively. Counting maximal spaces through isotropic lines gives

    M_(2m) = (2^(2m−1)+1) M_(2m−2),   M_0=1.

So M_8=114939. Each weight-two isotropic line on a pair has three choices; a self-dual code containing such a line splits it off because orthogonality forces every restriction to that pair to be proportional to it. Distinct such lines in the same code have disjoint supports. Inclusion-exclusion over disjoint coordinate pairs yields the number with no weight-two words:

    N = Σ_{k=0}^4 (-1)^k 8!/((8−2k)! 2^k k!) × 3^k M_(8−2k)
      = 114939−74844+51030−34020+8505
      = 65610 = 30×3^7.

The explicit distinct phase-twisted codes exhaust the minimum-four Hermitian spaces. The fixed/moving decomposition and Turyn construction are classical; this is a self-contained count and application to the specified labels, not a novelty claim about them.

The support condition of §4.1 is now exactly C∩D={0,1}, independently of the relative phases. Hence the number of labelled Golay codes preserved by this fixed global channel cycle is 30×8×3^7=524880. If the global channel swap is also required, conjugation maps f to −f. Equality holds iff 2f is constant mod three, i.e. the relative phase vanishes. There are exactly 240 codes invariant under the entire global channel S3. This recovers the Turyn form without first declaring the pair-repetition sector.

Independent check: the extended Golay code is unique up to coordinate permutation, with automorphism group M24. Its labelled copies form S24/M24. ATLAS identifies the fixed-point-free order-three class as 3B (cycle shape 3^8) and gives centralizer order 504. The number fixed by the prescribed permutation is therefore |C_S24(R)|/|C_M24(3B)|=3^8×8!/504=524880. This independent group-theoretic count agrees. The Mathieu class is not a Monster class.

## 5. Spatial selection: no marked diagonal required

A cube isometry is an axis permutation p and bit-flip vector m, acting on vertices by v→p(v)+m and on labels by (i,v)→(p(i),p(v)+m). It is proper iff sgn(p)(−1)^|m|=1. There are 24 proper rotations and 48 full isometries. Proper rotations preserve the fixed oriented-arc graph. The incidence permutation of an improper isometry need not preserve that oriented registration.

Only four of the 30 length-eight binary codes are invariant under all proper cube rotations: C_aff, C_star, D_+, D_−. The first two are invariant under all 48 isometries; the last two are exchanged under reflection. This follows from the complete census of §4, and the seven proper-rotation orbits of all 70 four-vertex subsets: square faces (6), stars (8), positive paths (12), negative paths (12), diagonal rectangles (6), corner plus isolated vertex (24), tetrahedra (2).

For a phase-twisted moving code to be invariant, both support codes C,D must be invariant under the vertex permutation, and

    f_(g(v)) − sgn(p) f_v = constant mod 3.

This follows from the diagonal stabilizer proved above and the effect of a global channel permutation on F4 values: multiplication by a common scalar, with conjugation for odd p. All 2,187 normalized fields are tested. The only proper-rotation invariant choices are f_v=k(|v| mod 2), k=0,1,2. Analytically the even bit flips have order two and are transitive on each parity tetrahedron. The constant difference for such a flip must vanish after applying it twice in Z3. Hence f is constant separately on the tetrahedra. A proper rotation with odd p swaps tetrahedra and conjugates the phase, so any two constants work. An improper single-axis flip with no axis permutation forces the two constants equal.

Among the four rotation-invariant support codes, the only ordered complementary pairs are (C_star,D_+), (C_star,D_−), (D_+,C_star), (D_−,C_star). The affine code has no partner. Therefore the complete selection counts are:

| Added symmetry conditions | Labelled Golay codes |
|---|---:|
| Fixed global channel cycle | 524,880 |
| Also every proper cube rotation | 12 |
| Also the global channel swap | 4 |
| Also a reflection-invariant moving support system | 2 |
| Instead require all spatial isometries of the whole code | 0 |

The fourth row selects exactly the two star/path registrations, with uniform relative phase. Reflection of the moving support system is natural for the neighbourhood operator B; this is distinct from imposing reflection symmetry on the entire code, which is impossible within the stated global-cycle class. The two survivors have opposite chirality. All twelve rotation-preserving codes are explicitly constructed and checked under all 24 proper rotations (288 full code-set comparisons), global cycle, global swap, and failure of at least one improper isometry. The classification concerns this fixed label action, not every possible embedding of a cube group in M24.

## 6. Locality on the original spherical arc graph

Reconstruct the graph of checkpoint 04 from integer signed cross products: two labels are joined if their directed arcs have the same starting vertex or are reverse arcs. This is the truncated-cube graph, 24 vertices and 36 edges, diameter six. Here radius means number of graph edges, not physical or spherical radius.

For a ball B, any independent local predicate admitting every codeword must accept its projection pi_B(G). The most restrictive such test accepts exactly that projection. Its annihilator is the set of dual checks supported within B (extend linear functionals on B by zero). Since G is self-dual, these checks are simply its codewords supported within B. Intersecting all local projection constraints yields the orthogonal complement of the span of all these shortened checks. This establishes a bound even for arbitrary independent nonlinear local predicates, but not for message-passing algorithms, hidden variables or multistep transport.

For either untwisted star/path code the exact results are:

| Radius | Labels per ball | Rank of all supported checks | Admitted patterns |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 16,777,216 |
| 1 | 4 | 0 | 16,777,216 |
| 2 | 8 | 0 | 16,777,216 |
| 3 | 14 | 8 | 65,536 |
| 4 | 20 | 12 | 4,096 |
| 5 | 23 | 12 | 4,096 |
| 6 | 24 | 12 | 4,096 |

At radius three the union of supported nonzero checks is **exactly the 24 columns of K**, the two-channel stars. Their span is im K. No additional chiral constraint appears. All admissible projections of the positive and negative untwisted codes coincide on every ball through radius three: checked directly using projected word sets as well as shortened dual checks. At radius four the complete ranks are twelve, so the local projection constraints determine the two different codes. At radius two no nonzero check is supported, even though each ball contains eight labels. The three-step constraints leave 16 times as many admitted patterns as the full code. The same rank profile holds for the six star-moving phase/sign variants, with phase-twisted star checks. The old affine-moving branch already has rank twelve at radius three (68 supported checks), so the increased proper rotational symmetry in our new registration costs greater local range in this particular test. This is registration-dependent, not a universal Golay locality claim.

The user's unbounded web idea therefore has a specific mathematical question to resolve: how can cells transport or enforce the four remaining global parity constraints, rather than merely repeat the local star operator? No infinite cell gluing or physical field has been derived here.

## 7. Reconnect to checkpoints 01–05

The new codes are not inequivalent new exceptional codes. Explicit common vertex relabelings transport the entire 4,096-word set of the exact checkpoint-05 branch into each of the four untwisted rotation-invariant codes. For the star-moving negative-path code, the old-to-new vertex permutation is [0,1,2,4,6,7,3,5], applied identically to all axis blocks. All maps are supplied in JSON. They preserve the classical Leech lattice's common-parity and coordinate-sum congruences, so the corresponding lattices are isometric. Transporting the quotient, group and tensor conventions transports the preceding classical Griess construction. This is not a claim the relabeling itself is a cube isometry.

Every proper rotation now acts as a literal coordinate automorphism of the registered Golay code and thus the Leech lattice. The action is regular on the 24 incidence labels: only the identity fixes a given label. The rotation group S4 is therefore realized as a regular subgroup of M24 in this coordinate registration. The cycle census is one identity, nine of type 2^12, eight of type 3^8, six of type 4^6. This agrees with the corresponding ATLAS cycle shapes (2B, 3B, 4C in M24). We have not constructed a coherent lift of all 24 elements to the Griess algebra in the extraspecial sign convention; doing so requires checking the group relations, rather than individually assigning phases. The earlier geometric Monster 3C lift and classical 3A triality are distinct and remain unchanged. The complete classical triality dictionary is still open in the previous gauge.

## 8. Verification and boundaries

The standard-library executable checks all 30 labelled binary codes independently by two enumerations, 240 complementary pairs (983,040 word instances), 660 excluded pairs by explicit weight-four witnesses, 65,610 distinct Hermitian generator matrices, all 2,187 relative phase fields, all twelve proper-rotation candidates, and all 65,536 kernel words of K. The larger count 524,880 is obtained by proof, reduced census, and an independent ATLAS count, not by materializing all their full word sets. It reconstructs the exact arc graph, tests local rank profiles for the twelve candidates and the original branch, and checks 504 projection/shortened-dual cardinality equalities for the original and two untwisted new codes. It directly compares the positive and negative projections through radius four. The JSON includes all masks, bases, operator columns, phase choices, local ranks, transport permutations and assertion counts.

**What changed:** the marked diagonal is no longer necessary, and the local moving sector comes from a native integer coefficient matrix combined with a natural cube neighbourhood operator. Under explicit symmetry and coding requirements the possible choices reduce to two reflection-related registrations. Their global chirality is invisible to independent short-range occupancy tests.

**What remains open:** the reduction to a binary carrier, the tensor attachment, the choice to impose a global chiral path constraint, and the distance/self-duality requirements for classification have not been derived from the native continuous/complex recurrence. Neither the Monster's necessity nor a physical cosmology has been proved. There is no independent review or exhaustive literature-priority assessment. The established coding constructions and finite-field decompositions are not new. `mmgroup` is not installed; a package index query failed due to unavailable network name resolution, so there is no independent Monster-software comparison. No full triality or simultaneous cube-group lift was attempted here. The existing repository and all previous checkpoint bytes are unchanged.

Next research target: propagate the global chiral checks through explicitly overlapping cube cells, testing gluing consistency and possible obstructions, and subsequently investigate a coherent lift of the full proper cube rotation group in the existing extraspecial algebra. These are proposed targets, not completed results.

## Sources and reproduction

- Native integer coupling, pinned source: https://github.com/pzychozen/trioctagon-physics/blob/73589d690cc87eec038fdb086d60e18280b5ec02/kernel_physics/dynamics.py#L1-L13 . Paper B, *Triadic Chirality and Orientation Geometry*, v0.1.2 §9 equations (25)–(26): https://github.com/pzychozen/trioctagon-physics/blob/73589d690cc87eec038fdb086d60e18280b5ec02/papers/PAPER_B/publication/v0.1.2/PAPER_B_TRIADIC_CHIRALITY_AND_ORIENTATION_GEOMETRY_PUBLICATION_v0.1.2.md#L314-L336 . Only the integer coupling and stated covariance are reused.
- Extended Hamming/Golay code uniqueness, Turyn construction, M24 automorphism group: https://errorcorrectionzoo.org/c/hamming844 and https://errorcorrectionzoo.org/c/extended_golay . Other classical group-algebra and geometric realizations are contextual; no priority claim is made.
- Hermitian self-dual code classification background: https://www.math.is.tohoku.ac.jp/~mharada/research/codes/hsd4.htm . The labelled count here is derived by explicit mass and inclusion-exclusion.
- ATLAS of Finite Group Representations, M24 conjugacy-class centralizer orders: https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/M24/ . Natural 24-point action, cycle types: https://brauer.maths.qmul.ac.uk/Atlas/v3/permrep/M24G1-p24B0 .
- Checkpoints 01–05, preserved; Martin Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5, https://arxiv.org/abs/2002.10921 . Classical lattice and algebra bridge; no new full multiplication calculation in this checkpoint.

After extracting the archive, run with Python 3.10+:

```
python monster_selection_experiment.py > monster_selection_results.json
```

The only required historical input is the unchanged `monster_cube_results.json`. No additional Python package, network access, or model call is needed. The checkpoint manifest inventories the previous archive entries and new files.
