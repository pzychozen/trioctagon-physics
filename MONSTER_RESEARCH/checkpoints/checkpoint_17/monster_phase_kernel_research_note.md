# Monster research — checkpoint 17
## Constructive recovery of the missing 2^15 phase kernel

4 December 2026 · exact finite calculation and classical-theorem crosswalk

**Disposition.** The outstanding CP16 target is attained in the retained classical Griess representation. Fifteen explicit commuting involutions, already words in the 35 retained generators, generate an elementary abelian group K of order 32,768. They fix precisely the 468-dimensional three-E8 subalgebra pointwise, have the complete joint weight-two grading expected from Shimakura's construction, and admit a unique invertible binary intertwiner with the coordinates recovered in CP16. The intertwiner is established on the actual actions, not inferred from group orders or multiplicity counts. With the standard classical Griess/lattice-VOA identification, Shimakura's stabilizer theorem supplies the matching upper bound, giving the full three-E8 stabilizer and its exact order. No new VOA existence theorem or physical derivation is claimed.

## 1. Retained inputs and scope

CP14 constructed four nearest-sextet lifts and the three local 156-dimensional algebras. CP15 calculated the exact image of the 35 retained full-action generators on the 1,488 local idempotents. CP16 established explicit Witt coordinates and identified the restricted image with

\[
H_{\rm res}\cong (C_2)^{20}\rtimes(\mathrm{GL}(5,2)\times S_3),\quad |H_{\rm res}|=62,910,533,468,160.
\]

The outstanding question was whether the full 196,884-dimensional action contains the 15-dimensional phase kernel of the three-E8 simple-current extension. CP16 had located only a 13-dimensional pointwise-fixing subgroup inside the extraspecial group Qx. This checkpoint completes that construction without choosing a new geometric frame or a new set of 35 generators.

The executable imports CP15's read-only reconstruction and checks its generator hash against the saved record. It rebuilds CP10's classical triality dictionary from the retained source definitions (skipping unrelated expensive earlier checks and output-writing code), checks the exact source dictionaries and all 98,280 short-line coordinates against CP15, and checks triality's order and weighted orthogonality on its disjoint blocks. All calculations in this checkpoint use integer matrices, dyadic scale factors and binary elimination. No repository modification or independent `mmgroup` comparison is performed.

## 2. The extraspecial subgroup and its triality image

In the retained 24-bit quotient of the Leech lattice, write a label r=(a,b) with a,b in F2^12. Its real spin action is

\[
P_r e_t=(-1)^{b\cdot t}e_{t+a},\qquad
P_rP_s=(-1)^{b\cdot c}P_{r+s}\quad(s=(c,d)).
\]

Write z for the central involution, acting as minus identity on W and as plus identity on U+V. On a short-line basis element X_s, a Pauli lift acts by the commutator character (-1)^{B(r,s)}, where B is the nondegenerate binary symplectic form.

Let L be the span of the quotient labels of the 360 short lines supported on the three pure eight-coordinate blocks. Direct binary elimination gives the following basis, encoded as a+(b<<12) in the unchanged CP09 gauge:

```
11747328 11759616 2129920 15597568 8392704 15749120
7901184 10166271 11685888 2658304 11407360 15068595
```

All twelve basis labels are singular, all 66 distinct pairs have zero polar pairing, and the rank is twelve. Thus L is a maximal totally singular subspace of the 24-dimensional quadratic quotient, and L^perp=L. The pointwise kernel within Qx consists precisely of the two signed lifts of each r in L: fixing the local matrix sector is automatic, and fixing the local short-line sector is equivalent to B(r,L)=0. Since L is totally singular, these lifts are involutions and commute. The kernel K0 is elementary abelian of order 2^13, with basis z and the twelve positive-convention P_r lifts (positive convention means the chosen representative (r,0), not a claim about entries in the spin matrix).

Let tau be the exact CP10 classical triality lift. It preserves the local subalgebra, so K1=tau K0 tau^-1 fixes that subalgebra pointwise as well. Construct all thirteen conjugates by actual multiplication of the sparse matrices in the full representation. Although tau mixes basis elements, every conjugate here is a signed permutation matrix. All 26 candidate operators are checked to be involutions, to preserve the metric, to fix each of the 468 local basis elements, and to commute pairwise on all 196,884 coordinates. Their joint character rank is exactly 15 (§3), with the first thirteen independent and precisely two additional basis elements selected:

\[
K=\left\langle z,P_{r_1},\ldots,P_{r_{12}},\ 
\tau P_{10166271}\tau^{-1},\ \tau P_{15068595}\tau^{-1}\right\rangle\cong(C_2)^{15}.
\]

Each P lift is a product of the already available 24 Pauli generators and their central commutator. The two new generators are therefore not independently imported Monster elements. All eleven dependent conjugates are expressed as explicit products of this basis in the JSON; each relation is checked on the full coordinate basis. It follows that K=K0K1, |K0 intersection K1|=2^11, and the additional factor is 2^2=4, not a further large group needing enumeration.

## 3. Exact simultaneous character decomposition

The 26 signed permutations induce unsigned orbits of sizes 1, 2 or 4 on the classical Griess basis, with counts 660, 2,880 and 47,616, respectively. For each orbit choose its first basis coordinate, record the binary word and sign taking that coordinate to every other point, and record dependent-generator sign equations at the representative. Since the generators commute, those equations propagate over the orbit. The compatible characters are in bijection with the unsigned orbit. Fourier sums over each orbit give a complete orthogonal eigenbasis F with entries 0, +1, -1. Each orbit of size m contributes m mutually orthogonal eigenvectors of squared Euclidean norm m. The Griess metric is constant on every such orbit. No numerical eigensolver or floating sign tolerance is used.

For each joint character c, its 26 sign bits determine whether each candidate acts by plus or minus identity. The exact binary span of these character rows has rank 15. Since the simultaneous basis spans the entire representation, that rank proves the generated group has exactly 2^15 distinct transformations. Selecting independent columns supplies the fifteen generators in §2. The executable separately multiplies these selected signed permutations to check all 26 candidate relations directly and checks every chosen generator on every column of F. The fixed subspace of K is checked by the support of its trivial-character eigenvectors: it is exactly the previously retained 468 local basis coordinates, not just a space with the same dimension.

The joint eigenspace dimensions are:

| Number of characters | Multiplicity per character | Contribution |
|---:|---:|---:|
| 1 | 468 | 468 |
| 93 | 64 | 5,952 |
| 23,808 | 8 | 190,464 |
| 8,866 | 0 | 0 |
| 32,768 | | 196,884 |

This is a direct calculation of the full weight-two action. The 8,866 absent labels are not claimed absent from the infinite-dimensional VOA; in the classical simple-current description they have higher lowest weight.

## 4. Constructive identification with CP16's grading

The comparison requires more than the preceding census. CP16 defined

\[
\mathcal S=\{((x_1,y),(x_2,y),(x_1+x_2,y)):x_1,x_2,y\in\mathbb F_2^5\}.
\]

The new eigenbasis initially uses a different 15-bit character convention. Reconstruct each of the 35 full-action generators: the four nearest-sextet lifts from CP14's stored spin origins and signed Pauli images, the six CP09 coordinate lifts, the 24 Pauli generators and tau. The nearest spin matrices' exact Gram and intertwining conditions are checked again. For every generator, verify its restriction on all 1,488 stored local idempotents equals the corresponding CP15 permutation. Compute its action in the joint basis by integer sparse multiplication F^T A F; the omitted diagonal normalizations of F change nonzero coefficients' sizes but not their positions. Use bounded column blocks for nonmonomial A. Every nonzero coefficient is checked to map a character to the same predicted output character. This proves all 35 generators normalize K and induce invertible 15-bit actions on its dual.

Let A_g be this computed character action and B_g the corresponding action on the CP16 gluing coordinates. Solve the homogeneous binary linear equations

\[
T A_g=B_g T \qquad (g=1,\ldots,35)
\]

for all 225 coefficients of T. The equation rank is 224 and the solution space has dimension one. Its sole nonzero element is invertible. Its columns (least significant bit first, with output x1, x2, y in successive five-bit blocks) are

```
16912, 15229, 8984, 5155, 3137,
4230, 2274, 1191, 24, 32,
64, 128, 768, 16, 512
```

Every one of the 32,768 graded labels is now matched individually to the correct classical weight pattern and multiplicity, including the absent labels. For present nonzero characters the individual channel weights agree, not merely their sorted pattern. The zero grade is the local algebra, consisting of three local weight-two spaces rather than a single joint idempotent weight pattern. The recovered map is thus an actual equivariant crosswalk between the observed finite Griess grading and CP16's quadratic gluing, with no choice between alternative intertwiners left within these fixed conventions.

In the new coordinates, the phase group is the dual vector space S*. For k=(u,v,w) in F2^5 x F2^5 x F2^5 and s=(x1,x2,y), its action on the corresponding grade is

\[
\boxed{\chi_k(s)=(-1)^{u\cdot x_1+v\cdot x_2+w\cdot y}}.
\]

The explicit word for each coordinate character in the fifteen selected operators is given by the corresponding row of T (equivalently by T^T on k). These fifteen words are stored in the results. The characters multiply by addition of labels, so all 32,768 are recovered. The direct calculation identifies the weight-two action of the full phase kernel, without assuming a module-by-module construction at every higher VOA weight. The product is graded: if two eigenvectors have characters c,d, their Griess product has character c+d or is zero, because K consists of algebra automorphisms. In particular, all phases preserve the full product, not only the fixed subalgebra or a chosen state. This argument inherits the validity of the classical CP10 triality and Qx action formulas; it is not an exhaustive enumeration of Griess basis products.

## 5. Involution character census and local-axis correspondence

A length-32,768 integer Walsh transform of the computed multiplicity function gives the trace of every phase operator on the full representation. Removing the fixed identity line gives the following exact traces:

| Class in the Monster | Trace on 196,883 | Count within K |
|---|---:|---:|
| Identity | 196,883 | 1 |
| 2A | 4,371 | 1,488 |
| 2B | 275 | 31,279 |

Class names use the published character table [4]; trace values themselves are computed from F. This is another independent check against the known group. All nonidentity operators are involutions by the rank and commuting-generator proof.

The 1,488 2A elements have a particularly useful registration. For a CP16 local nonsingular label (x,y) in channel j, its polar pairing with the channel component of s gives a functional on S:

\[
 k_A=(y,0,x),\qquad k_B=(0,y,x),\qquad k_C=(y,y,x),\quad x\cdot y=1.
\]

The code maps each such functional through T^T to its actual phase operator. All 1,488 are distinct and their set is exactly the computed trace-4371 set. Moreover their labels transform dually to the character action under all 35 generators; this equivariance is checked for every marked axis. This proves an explicit equivariant bijection, not just equality of counts. We have not separately evaluated every axis's Miyamoto involution by spectral polynomial of its multiplication operator, so the reported identification is specifically via polar pairing, computed group character and equivariance.

## 6. Exact order of the full stabilizer: use of the classical theorem

Let H be the group generated by the 35 retained full-action transformations, and let A0 denote the three-block local subalgebra of dimension 468. Its restriction to A0 has the exact image order from CP15/16. The explicit K lies in its restriction kernel. Thus, **independently of identifying the VOA frame**,

\[
|H|\ge 2^{15}|H_{\rm res}|=2,061,452,360,684,666,880.
\]

To turn this lower bound into an equality we use the classical lattice-VOA identification, not an inference from the numerical match:

1. In the standard Leech-orbifold construction of the unital Griess algebra, U+V is the weight-two space of V_Lambda^+. Its U basis is the symmetric oscillator sector and its V basis consists of the signed norm-four exponential pairs (up to the standard nonzero normalization and choice of signs). W is the twisted-sector contribution. The retained construction uses precisely these classical sectors [1, 2].
2. For each of the three coordinate blocks, the raw local short vectors have integer span 4E8: Hermite normal form agrees exactly with the span of 4(e_i-e_7), 8e_7 and 2(1,...,1) in eight coordinates, with determinant 4^8. After the retained normalization by sqrt(8), these are three orthogonal sqrt(2)E8 sublattices of the registered Leech lattice. Their local weight-two spaces consist of 36 oscillator coordinates and the 120 exponential pairs supported in that block. Hence the entire A0 is the weight-two space of the natural full subVOA U0=(V^+_{sqrt(2)E8})^3 under the standard classical identification. Signs of individual short-line basis vectors do not affect this span. This uses the standard FLM correspondence between the classical representation and the lattice-orbifold realization; we have not implemented a general VOA isomorphism.
3. V^+_{sqrt(2)E8} is the RM(2,4) code VOA [3]. The code is generated by its weight-four words: exact enumeration of all 2048 codewords gives weight-four span rank 11. By the standard code-VOA fusion rule, the Ising frame and the top vectors for those words, all of weight two, generate that code VOA. Therefore U0 is generated by A0. In the standard identification Aut(V^natural)=Monster=Aut(unital Griess algebra), preserving A0 is equivalent to preserving U0, and fixing A0 pointwise is equivalent to fixing U0 pointwise.
4. Shimakura Theorem 4.17 and Corollary 4.18 establish that this full VOA stabilizer has pointwise kernel S* of order 2^15 and image of the stated order [2]. The theorem now bounds H from above by the same order as our constructive lower bound. Thus H is the entire standard three-E8 stabilizer, and its restriction kernel is K. The precise order agrees with the corresponding maximal 2-local subgroup listed in the ATLAS [5].

Within those classical identifications the result is

\[
\boxed{1\longrightarrow(C_2)^{15}\longrightarrow H\longrightarrow
 (C_2)^{20}\rtimes(\mathrm{GL}(5,2)\times S_3)\longrightarrow1},
\]

\[
\boxed{|H|=2^{46}3^3\cdot5\cdot7\cdot31=2,061,452,360,684,666,880}.
\]

The outer extension by K is not asserted to split. The independent finite results (K, its grading, its normality in H, and the lower bound) do not require the upper-bound VOA argument. This is a classical theorem-assisted identification, not a fresh enumeration of H's order or a proof of VOA uniqueness. H is a proper maximal subgroup, not the entire Monster. CP10/14 already provided a frame-breaking generator using the classical maximality results. Those full Monster constructions are not repeated here.

## 7. Verification and reproducibility

Exact executed checks in the final script include:

- 26 full signed-permutation involution checks on 196,884 coordinates each; 325 commuting-pair checks on the full representation (63,987,300 coordinate comparisons).
- All 26 candidate relations re-evaluated as products on 196,884 coordinates (5,118,984 comparisons).
- All 15 selected operators checked on the complete eigenbasis (2,953,260 column checks).
- All 35 full transformations checked for actual CP15 restriction and for grading covariance on 8,308,752 nonzero coefficients of the transformed matrices.
- Full binary intertwiner computation, all 32,768 grading multiplicities, all 32,767 nonidentity trace classifications, 1,488 distinct axis-dual characters and 781,200 pairing comparisons for their equivariance.
- Exact Hermite-normal-form lattice checks and the RM(2,4) weight-four span.
- Negative control: the first single-qubit Pauli translation outside the kernel changes signs on 192 local basis coordinates. An arbitrary Pauli is not a phase symmetry fixing the local algebra.

Run `OPENBLAS_NUM_THREADS=1 python -B monster_phase_kernel_experiment.py` beside the retained files in an extracted archive (Python 3 with NumPy, SciPy, SymPy). The script writes only `monster_phase_kernel_results.json`, and rebuilds the matrices from the retained data. Check counts refer to executed comparisons, not to independent mathematical theorems. The earlier first attempt at this checkpoint exceeded the command time budget while doing repeated small sparse-matrix blocks; the final implementation uses the complete matrix for monomial actions and bounded larger blocks for nonmonomial actions. A clean extraction of CP16 passed the previous checksums and the final script ran to completion there. The exact prior archive is retained, including all previous limitations and failed controls.

## 8. Source and claim boundaries

[1] Martin Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5, §§6–10; https://arxiv.org/html/2002.10921v5. Classical representation, extraspecial action and triality; CP10 and CP14 supply the retained gauge and prior tests.

[2] Hiroki Shimakura, *An E8-approach to the moonshine vertex operator algebra*, J. London Math. Soc. 83 (2011), 493–516, DOI 10.1112/jlms/jdq078; https://arxiv.org/pdf/1009.4752. Remark 4.12, Proposition 4.15, Theorem 4.17, Corollary 4.18 (printed pp.21–22 visually inspected). Standard lattice subVOA embedding, grading multiplicities and stabilizer theorem. The known theorem supplies the upper bound, not the finite construction of our specific phase generators.

[3] C. H. Lam, S. Sakuma, H. Yamauchi, *Ising vectors and automorphism groups of commutant subalgebras related to root systems*, Math. Z. 255 (2007), 597–626; https://arxiv.org/pdf/math/0507371, preprint §4.1–4.2 (printed pp.14–15 visually inspected); RM(2,4) and local Ising-vector identification. Standard FLM lattice-orbifold identification and the code-VOA generation/fusion rule are used in §6. See also FLM, *Vertex Operator Algebras and the Monster*, Academic Press (1988), Chapter 12, and the literature cited in Shimakura's Remark 4.12.

[4] Geoffrey Mason, *Vertex Operator Algebras, Modular Forms and Moonshine*, Lecture 1, p.2 (visually inspected), https://inspirehep.net/files/add03377146c1364f2f7db5da87037f6; character table entries for classes 2A/2B. See also Thomas Breuer's character-table verification, https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/htm/ctblm.htm.

[5] ATLAS of Finite Group Representations, Monster group M, maximal subgroups table, https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/M/ (order of the subgroup of shape 2^{5+10+20}.(S3 x L5(2))).

**Closeout.** The specifically outstanding phase-kernel construction is now complete, and the three-E8 stabilizer is identified using established classical mathematics. This does not derive binary reduction, code constraints, phase lift choices or the Monster's necessity from the native continuous TriOctagon dynamics. Novelty has not been established. No independent review or external `mmgroup` comparison has been completed. Before a publication claim, independently review the entire checkpoint chain and separate the original geometric registrations and computational witnesses from classical theorems. A future quantum-software investigation should be separate and should not treat this finite group construction as an implementation of the continuous nonlinear recurrence.
