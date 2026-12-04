# Monster research — checkpoint 11
## Explicit conjugacy of the registered hexacode scalar and classical triality; a precise obstruction to an unchanged six-port frame

3 December 2026 · exploratory exact mathematics · continuation of checkpoint 10

**Main result.** For the exact internal hexacode scalar lift `g` selected in CP10, we construct an explicit five-factor Monster element `c` with `c τ c⁻¹ = g`. The equality is verified in both directions on a generating set for the entire 196,884-dimensional real unital Griess algebra. The proof is conditional on the classical construction of that algebra, its automorphism group, and the CP10 sign convention. The factors are specified by explicit matrices and signed Pauli labels, not merely by conjugacy class or existence. Separately, the original geometric six-port partition is not a Golay sextet. We prove that a flat, blockwise four-coordinate Hadamard operation on those unchanged ports cannot preserve the Leech lattice. Exhausting all genuine sextets and block correspondences gives an exact minimum of six coordinate memberships that must be reassigned to make such a partition possible.

This answers CP10's explicit conjugacy question for one specified lift, not the origin or necessity of the Monster. The curved vesica geometry and native nonlinear recurrence have not been proved to force the classical binary and lattice operations. No repository files are modified; this is an external cumulative research checkpoint.

## 1. Retained input and conventions

Use the positive star/path Golay registration, 24 labels `8i+v` (channel `i=0,1,2`, binary cube vertex `v=0,…,7`), exact lattice basis and hyperbolic quotient of CP09–10. CP10's complete triality dictionary is reconstructed by executing only the hash-pinned construction spans of its script. We do not execute its result writer or alter its source. The codewords, signed Parker representatives, short-line labels and spin origin conventions are the CP10 ones. The sparse triality matrix has common denominator eight. The inverse is computed using the exact diagonal metric (norm squared two for U off-diagonal basis elements and one otherwise). Both action and inverse are in column-vector convention; rightmost factor acts first.

Write

\[
\mathcal A=U\oplus V\oplus W,
\quad U=\operatorname{Sym}_{24}(\mathbb R),\quad
V=\mathbb R^{98280},\quad W=S\otimes\mathbb R^{24},\quad \dim S=4096.
\]

The unit is `I/4`. Lattice coordinates in the script are raw integers; dividing by `sqrt(8)` gives the physical Euclidean normalization. In particular short lines have squared length four. The 24-bit label `r=a+4096 b` represents the two 12-bit vectors of a Pauli operator

\[
P(a,b)e_t=(-1)^{b\cdot t}e_{t+a},
\qquad P(a,b)P(c,d)=(-1)^{b\cdot c}P(a+c,b+d).
\]

A signed label `(r,s)` is `(-1)^s P(a,b)`. Its action on U is trivial, its action on V is given by the extraspecial commutator sign, and it acts as `P⊗I` with the appropriate central sign on W. We use `Qx` for the extraspecial group and `q` for the final specific correction. Distinguish the central involution `x` of Qx from the script letter `x` used for the CP10 nonmonomial generator `ξ`.

The standard four-group has `F={1,x,y,z}`, `y=xz`, with `z` the positive signed `x_Ω` (label 12288 in this gauge). The CP10 normalizer obstruction still holds: `g` acts trivially on F, whereas `τ` cycles its nonidentity elements. A conjugator cannot lie in `N_M(F)`; it cannot lie in `Gx=C_M(x)` either. We retain these as exact constraints, not reasons to abandon global conjugacy.

The target `g` is the first order-three scalar entry with character 782 in the retained CP10 census, reconstructed by its six-generator breadth-first section and the CP10 cube-defect correction. Its permutation (old label to new label, zero based) is

```
0,3,6,5,2,1,4,7,9,13,15,11,12,8,10,14,19,16,18,17,22,21,23,20
```

Its entire 4096-state permutation and phase array are saved in the result JSON. We verify `g³=I` on all 196884 basis labels/signs and trace 783 on the unital space. This selects an actual previous lift, not a newly chosen arbitrary element of the same class.

## 2. Move classical triality into a centralizer

The CP10 nonmonomial operation `ξ` is a Griess automorphism arising from an orthogonal Leech lattice matrix and compatible real Clifford operator. We first revalidate its lattice basis and all short lines, along with its spin intertwining on the full Pauli generator basis. Conjugation by `ξ` sends `z` to the signed label `(8241152,0)`; its translation part vanishes. Directly compare signs on every nonzero entry of the complete τ matrix. The result is

\[
\tau x\tau^{-1}=y,\quad \tau y\tau^{-1}=z,\quad
\tau z\tau^{-1}=x,\qquad [\tau,\xi z\xi^{-1}]=1.
\]

The selected central sign of `ξ z ξ⁻¹` is checked on every nonzero spin-intertwiner coefficient. Merely matching the unsigned quotient label would not suffice: flipping the central sign makes the commutation false, witnessed by the nonzero τ entry (row 49428, column 98581).

Set

\[
h_0=\tau\xi^{-1},\qquad k=h_0\tau h_0^{-1}.
\]

Then

\[
h_0^{-1}xh_0=\xi z\xi^{-1},\qquad [k,x]=1.
\]

Thus `k` belongs to Gx. We recover its 24-dimensional orthogonal action from its effect on the rank-one diagonal matrices in U, and use 23 off-diagonal basis matrices to determine the relative column signs. The remaining global sign is fixed by the order-three requirement in the orthogonal cover. The recovered lattice matrix is precisely the inverse of the CP10 lattice matrix `O_ξ`. We test this assertion independently on **every one of the 300 U basis matrices**; no component outside U occurs and all coefficients match.

The recovered matrix, written as the integer numerator `O=2 O_ξ⁻¹`, satisfies `OᵀO=4I`, `O³=8I`. Its trace after division by two is six. We have reduced the next part of the search to ordinary 24-dimensional lattice matrices instead of arbitrary 196884-dimensional matrices.

**Negative control.** Choosing `h=τξ` instead of `τξ⁻¹` does not provide the same centralizer reduction. For the resulting conjugate of τ, the U off-diagonal input with basis index 24 has a nonzero V coefficient −1 at index 300. The wrong inverse ordering can thus appear correct on diagonal inputs and still fail. The executable retains this witness and the central-sign witness above.

## 3. Change the Leech frame

### 3.1 A finite candidate search using norm-eight classes

The classical Leech coordinate frames (crosses) are indexed by norm-eight vector classes modulo twice the lattice. A vector with four raw entries ±4 and all others zero is a norm-eight vector in the physical normalization. Its class depends only on the tetrad and the sign parity. See Wilson [2] for the standard frame/sextet construction. We use this known connection to propose candidate coordinate frames; we test the actual orthogonal matrices instead of inferring the desired conjugacy from their invariant class alone.

Enumerate all `2*C(24,4)=21252` tetrad/sign-parity representatives and test which quotient classes are fixed by O. There are 270 successful representatives, corresponding to **45 distinct quotient classes**. This count refers only to the enumerated tetrad shape, not to all norm-eight vector types or all invariant Leech frames.

For the first successful tetrad, mask 51 (coordinates `{0,1,4,5}`), its sextet is obtained from the five octads containing that tetrad by taking their complements within the respective octads. The six disjoint masks are

```
51, 204, 1589760, 2392320, 4331520, 8463360
```

Every pair union is an octad. Choose top-row mask 2165253 by the CP10 rule: one point per block, with top row XOR each block a Golay word. On each block construct the signed half-Hadamard operation `D(2I_4-J_4)/2`, with the sign change on its selected top-row coordinate. Denote this lattice operation by `A_L`; the script stores `A=2 A_L`. The exact matrix

\[
P=A^T O A/8=A_L^{-1}O_\xi^{-1}A_L
\]

is a signed permutation of order three. We do not assume the original physical ports are a sextet. This new tetrad partition is genuinely different.

### 3.2 Separate signs and permutations

Write `P=D_s σ`, with destination sign mask 2611239 and σ the permutation read from the nonzero entries. The permutation preserves all Golay words, and the sign mask is itself a Golay word. Since `P³=I`, the sign masks satisfy `s+σs+σ²s=0` in the binary code. Therefore `w=σs` obeys `w+σw=s`; conjugating by `D_w` removes the signs exactly. The computed mask w is 13011769.

The unsigned permutation σ has six fixed labels and six three-cycles. The target scalar g's underlying permutation has the same cycle type. We solve their actual M24 conjugacy using the CP10 generators of the complete Golay coordinate group. Map five fixed points to five fixed points of the target, using orbit transversals and successively taking stabilizers. Enumerate the remaining stabilizer candidates. A witness appears after 77 candidates in this particular deterministic search:

```
2,5,4,3,6,1,0,7,19,22,11,9,14,12,17,20,8,10,16,21,18,23,13,15
```

This permutation `m` is checked on all 4096 words. With `B_L=m D_w`, direct matrix multiplication establishes

\[
 B_L A_L^{-1}O_\xi^{-1} A_L B_L^{-1}=O_g.
\]

This gives an exact 24-dimensional conjugacy, but the corresponding operators in the Griess algebra may still differ by an extraspecial action. Equal lattice matrices alone cannot finish the proof.

## 4. Lift both new matrices and correct the residual phase

For each of `A_L`, `B_L`, and the retained `O_ξ`, the executable checks:

- Orthogonality and integral unimodular change of basis of the exact retained Leech lattice.
- The complete permutation of all 98280 short lines (with actual raw-vector equality up to sign, not just the quotient).
- Rank and quadratic/polar identities of all 24 quotient basis columns.
- A real signed Clifford matrix on the 4096-dimensional spin space. The two nonmonomial spin operators have 16 entries ±1/4 per column; the monomial one has one entry ±1. The exact norm and all intertwining equations for the 24 Pauli generator actions are checked on all 4096 columns.

Let `a,b` be the corresponding Griess lifts of `A_L,B_L`. In this gauge each acts on U by orthogonal matrix conjugation, on V by the lattice-induced short-line permutation with the sign of Pauli conjugation, and on W by the spin/lattice tensor product. The standard compatibility theorem in Seysen [1], §9.3, makes these elements of Gx. Alternatively their covariance on the five nonzero trilinear forms follows from orthogonality, short-line mapping and Pauli intertwining: UUU and UWW use orthogonal matrix/tensor covariance; UVV uses the short-line quadratic form with two signs canceling; VVV uses preservation of extraspecial multiplication; VWW uses the Pauli conjugation and rank-one lattice factor. The classical τ construction, already translated and checked in CP10, is used here as an inherited automorphism theorem. We do not independently reconstruct the classification of the Monster.

Define

\[
h=b a^{-1}\tau\xi^{-1},\qquad g'=h\tau h^{-1}.
\]

By §2, `g'∈Gx`. The matrix alignment proves that `g'` and g have identical lattice action in Co1. Thus `g'g⁻¹` lies in Qx. Its label is determined by the images of the zero spin state and the twelve spin basis-bit states at one tensor coordinate: the image of zero gives the translation and central sign, and the relative signs of the other twelve give the character. Direct full-vector evaluation yields

\[
 g'g^{-1}=(-1)P(919,2770),
\]

packed label 11346839 and central sign one.

Let `S_g` be the binary quotient action of g. For `q g q⁻¹ g⁻¹` to give this residual, the quotient label of q must solve

\[
(I+S_g)q_{\rm label}=11346839
\]

over F2. Exact elimination gives coefficient rank twelve. The selected solution is the label 120 (`a=120,b=0`, with positive central sign), a product of the four translation generators at bit positions 3,4,5,6. The actual signed Pauli multiplication rule, not just the quotient equation, gives central sign one for the commutator. Therefore `g'=qgq⁻¹` and

\[
\boxed{c=q^{-1} b a^{-1}\tau\xi^{-1},\qquad c\tau c^{-1}=g.}
\]

The inverse `c⁻¹` conjugates g to the classical τ. The notation in the executable is `QbAtX`, uppercase denoting inverse; `t=τ`, `x=ξ`, `a,b` the two new Clifford/lattice lifts, `q` the positive Pauli label 120. We do not claim this factor count is minimal. The operators a and b are explicit actions in the classical representation, not expanded into words in the previous 33 generators. CP10's generation theorem implies that such expressions exist; we do not compute them here.

## 5. Exact full-algebra certificate from a small generating set

A trace match, equality of eigenvalue multiplicities, or agreement on a few random vectors would not certify the result. Here there are two routes: the structural centralizer/quotient/Pauli calculation in §§2–4, and the following direct verification on an algebra generating set.

CP04 provides three pair families A, B, C, where `A_ij` is the symmetric off-diagonal basis element, `B_ij=X^-_ij−X^+_ij`, `C_ij=X^-_ij+X^+_ij`. The pair-sign dictionary in the current gauge is verified in the initialization. For a fixed family, products of incident edges give another pair relation (`L_ij*L_jk=2L_ik`), and squares give `4(D_i+D_j)`. Across two different families at the same pair, the product gives the third with coefficient −4. The retained 36-edge arc graph is connected and contains a triangle. Hence its 36 A and 36 B elements generate the full U plus the 552 two-coordinate V basis elements. Diagonals follow from the triangle and connected propagation. The graph is rederived and compared with the saved CP06 edge list.

In CP05 the 852-dimensional sector plus the single tensor seed

\[
w_0=\left(\sum_{t=0}^{4095}e_t\right)\otimes e_0
\]

generates the entire Griess algebra. The argument applies in this gauge: the 552 pair classes are diagonal Pauli characters and their sign labels span rank twelve, verified again here. Their invertible vector factors can be undone using multiplication by U (CP05 §5). The resulting character projectors separate all spin states in the uniform seed. U provides all coordinate vectors, giving W. For each spin translation, W products summed over the 24 coordinates and Fourier-inverted over the spin indices recover all short-line V basis elements, since the vector factor has trace 16. This is an algebraic generation proof, not a claim of materializing every intermediate product. See CP05 for the explicit inverse formulas.

Thus 73 specified inputs generate all of A. We calculate `c τ c⁻¹` and g on each of these inputs using exact sparse integer numerators with positive denominators. Every output coordinate, including zero coordinates, is compared after cross multiplication. All pass. We also evaluate `c⁻¹ g c` against τ separately on the same inputs. All pass. Two algebra homomorphisms agreeing on a generating set agree on the entire algebra, so this proves the full representation equality under the classical automorphism assumptions above. A dense matrix of size 196884 squared is neither constructed nor needed.

The direct comparison count is 73×196884 = 14,372,532 coordinates in each direction, not that many independent theorems. Exact rational actions keep small denominators; during the checked final words and residual extraction the recorded maximum input numerator magnitude is four, maximum denominator eight. Primitive operations have integer row sums bounded by 4096; the implementation checks safe numerator and denominator bounds before each step. The exact generator inputs, output hashes and denominators are recorded in the JSON. The proof is not a floating-point approximation, trace-only test, or modular equality with unknown lifting.

## 6. Return to the original six-port geometry

The original cell has six geometric ports (four labels on each of the six cube faces), with opposing port pairs `(0,3),(1,4),(2,5)` in the CP08/09 ordering. The masks are

```
85, 13056, 983040, 170, 52224, 15728640
```

**Only the three opposing-pair unions are octads.** The other twelve of the fifteen unions of different ports are not Golay words. A genuine sextet is a partition into six tetrads whose every two-block union is an octad. The physical ports are therefore not a sextet, despite having the same cardinalities.

### 6.1 A no-go theorem for the unchanged port partition

Suppose a proposed lattice map is a flat blockwise orthogonal transform supported on these six four-coordinate ports, with all entries in each block equal to +1/2 or −1/2. This includes all possible signed four-dimensional Hadamard blocks of the type used above. Choose coordinates i,j in two distinct ports whose union is not a Golay octad. The raw vector `4(e_i+e_j)` is a minimal Leech vector. Its image under this map has eight entries ±2, with support exactly the union of those two ports, and all others zero. The even-coordinate mod-four condition of the Leech lattice requires that support to be a Golay word. By selection it is not. Therefore the candidate does not preserve the lattice. No choice of signs or within-port permutations repairs this witness. The same proof applies if the six output blocks are permuted as whole blocks: select the input pair corresponding to a forbidden output union.

For a concrete case, choose i=0,j=8, from ports 0 and 1. The simple unsigned `H=(2I_4−J_4)/2` on every port gives the output recorded in the JSON. Its support is precisely the forbidden octad candidate. This proves a restricted local obstruction; it does not exclude more general continuous, nonlocal, or differently supported transformations derived from other native rules.

### 6.2 How many labels must be reassigned?

Enumerate all 10626 tetrads. The five octads containing a given tetrad yield its unique sextet. Check the six disjoint blocks and all fifteen unions explicitly for every tetrad, then deduplicate. The result is 1771 genuine sextets, as expected from the classical Steiner system.

| Number of original geometric ports present unchanged in a sextet | Number of sextets |
|---:|---:|
| 0 | 1768 |
| 2 | 3 |
| 1, 3, 4, 5, 6 | 0 |

Sharing whole ports is not the same as keeping most individual coordinates. For every sextet `S=(S₀,…,S₅)`, enumerate all `6!` assignments of its tetrads to the original ports `P₀,…,P₅`. Score an assignment by

\[
L(S,\pi)=\sum_{i=0}^5|P_i\cap S_{\pi(i)}|.
\]

This is the number of labels staying in their old port; `24−L` is the number reassigned. Exhaust all 1,275,120 pairs of sextet and assignment. The per-sextet maxima have the distribution:

| Maximum retained coordinates | Number of sextets |
|---:|---:|
| 6 | 36 |
| 8 | 333 |
| 9 | 96 |
| 10 | 876 |
| 11 | 288 |
| 12 | 102 |
| 14 | 36 |
| 18 | 4 |

In particular,

\[
\boxed{\min_{S,\pi}(24-L(S,\pi))=6.}
\]

Four distinct sextets attain the minimum, each with one optimal matching. The first is matched to the original six port positions by masks

```
23, 5888, 1507328, 232, 59392, 15204352
```

and reassigns the six labels `1,6,10,13,19,20`. This is a finite exact minimum over the stated partition objective, not a count of physical displacements or of moves under the native dynamics. The two particular sextets used for our conjugator have best retained-coordinate scores eight (sixteen reassigned memberships). We do not claim to have found a minimum-reassignment conjugator.

This is a useful answer to one narrow version of the original selection question: a local cardinality pattern of six groups of four is insufficient. The pattern of permitted eight-coordinate unions matters. A frame change needs to reorganize the grouping, not simply rotate or change signs on the existing faces. It remains an open question whether the native recurrence or the extended vesica network can produce such a reorganization as a required operation rather than an imported mathematical choice.

## 7. Verification and preservation

The executable requires Python, NumPy, SciPy and SymPy (run with Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0). It reads the CP10 construction source and earlier JSON, verifies the CP10 script SHA-256, and writes only `monster_conjugacy_results.json`. Important executed evidence:

| Item | Count/result |
|---|---:|
| Reconstructed τ octad blocks, exact metric/order | 759 |
| τ four-group sign-entry comparisons | 9,775,656 |
| ξ z ξ⁻¹ versus τ coefficient sign comparisons | 3,258,552 |
| Orthogonal Leech lattice/Clifford lifts revalidated | 3 |
| Short-line image comparisons across these lifts | 294,840 |
| Spin-generator column intertwining comparisons | 294,912 |
| Conjugated τ action on U | 300/300 |
| Tetrad parity representatives examined | 21,252 |
| Fixed tetrad reps / distinct fixed classes | 270 / 45 |
| M24 stabilizer candidates to witness | 77 |
| Final conjugacy, complete coordinate comparisons | 14,372,532 |
| Reverse conjugacy, complete coordinate comparisons | 14,372,532 |
| All tetrads to sextets | 10,626 |
| Sextet-block assignment scores | 1,275,120 |
| Explicit wrong sign / wrong order rejected | both |

Counters are exact finite comparisons, not independent theorem counts. The successful group identity uses the inherited classical framework plus explicit actions and the generation proof. It does not assert that the native three-state dynamics is conjugate to the Griess algebra. The previous 40 archive entries are copied unchanged into the cumulative checkpoint; the new manifest covers the prior files and all three new research files. Reproduction:

```bash
unzip monster_research_checkpoint_11.zip -d CP11
cd CP11
sha256sum -c SHA256SUMS_checkpoint_11.txt
OPENBLAS_NUM_THREADS=1 python monster_conjugacy_experiment.py
```

Save the distributed result JSON for byte comparison. The exact choices of candidate, representative and stabilizer traversal are deterministic in the tested environment. The result JSON contains both new lattice matrices, all three spin origins and generator image signs, the selected g's spin permutation and phase, the Pauli correction, and the generator comparison hashes. This is sufficient to rebuild the conjugator without relying on the search result being rediscovered. The code is a research executable, not a general Monster word solver. There is no independent external `mmgroup` comparison or independent mathematical review.

## 8. Disposition and suggested next concentration

The explicit conjugacy problem from CP10 is closed for this one retained scalar representative, conditional on the established classical Griess construction. No need to repeat order-three character counts merely to demonstrate that it is in class 3A. The two transformations are now concretely related; that does not identify them with each other or with an ordinary physical cube rotation.

The new port obstruction and exact six-reassignment lower bound are promising for a different question: whether the connected geometric web of CP07–08 has a native operation capable of changing port memberships while conserving the earlier constraints, and whether such an operation can realize a genuine sextet. A natural bounded next test is to compare the four closest sextets against the allowed local transports and chirality changes of that model, proving what cannot be achieved by fixed-port operations before adding any new rule. Keep this separate from the independent open question of deriving the binary reduction and phase rules from the continuous TriOctagon recurrence. Neither the size of the group nor an explicit conjugator answers why the Monster must exist.

## References

[1] Martin Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5 (2025), https://arxiv.org/abs/2002.10921v5 . Classical centralizer, lattice and spin construction, triality and trilinear form. CP10 records the source formula and sign conversion in detail. This checkpoint uses those formulas and group-theoretic facts, not an independent construction theorem.

[2] Robert A. Wilson, *Finite Simple Groups*, Chapter 5 notes, §5.3.2, p. 11, https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes5.pdf . Page visually inspected. Standard norm-eight coordinate frame and sextet background. Our search uses only the explicitly tested tetrad-shaped representatives.

[3] Ben Fairbairn, *Some Design Theoretic Results on the Conway Group ⋅0*, Electronic Journal of Combinatorics 17 (2010), R18, https://doi.org/10.37236/290 . Context for the known tetrad/sextet construction and Conway transformations. Only the abstract was inspected; no novelty claim is based on this source.

Internal authorities: CP04 local generation of U and the 852 sector; CP05 uniform-seed generation and exact product normalization; CP06 star/path registration and arc graph; CP07–08 connected cells and hexacode; CP09–10 retained signs, scalar lift, complete τ, and classical subgroup structure. All are included unchanged. The six-reassignment result is a computation in this particular geometric registration, not a claim about all possible Golay coordinate layouts.
