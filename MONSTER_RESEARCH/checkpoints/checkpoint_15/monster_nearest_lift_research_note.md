# Monster research — checkpoint 14
## Four nearest-sextet lifts, their exact generated groups, and a three-block obstruction

4 December 2026 · exploratory exact mathematics · continuation of checkpoints 12–13

**Result.** The four nearest-sextet operators derived from the cube body diagonals in checkpoint 12 lift explicitly to real orthogonal operators on the 4,096-dimensional spin space and, using the classical Griess construction, to order-three automorphisms of the entire unital 196,884-dimensional algebra. All four have character 782 on the nontrivial Monster module (class 3A). Their lattice images generate a 96-element group, and the particular four corrected lifts generate a group of order 1,572,864. The original three octad blocks reveal an obstruction: even adjoining the retained coordinate group, the entire extraspecial group and classical triality cannot generate the full Monster while this frame remains invariant. The three unit idempotents of the block decomposition recover three mutually annihilating 156-dimensional local algebras of the scaled E8 type. Classical triality makes the action on their 1,488 explicit idempotents transitive, but does not break the frame. The exact order of this last restriction group was not completed. The known CP10 frame-breaking coordinate extension removes the obstruction; with the classical normalizer and maximality results, any of the four new geometric lifts can replace CP10's nonmonomial generator in the full Monster generating set.

The result is conditional on the published classical Griess algebra and group identification. It is not a derivation of those constructions from the native continuous TriOctagon recurrence, a physical result, or an originality claim. No repository file was changed.

## 1. Reconstructing the four geometric operators

Use the CP06–13 positive star/path Golay registration, in coordinates `8j+v` for channel j and binary cube vertex v. This is the same registration as CP09–12, not the earlier singled-out diagonal. The executable rebuilds the star code and chiral path code and forms the three-block Turyn construction; the complete 4,096-word hash equals CP10's recorded hash. It reconstructs the integral Leech basis, hyperbolic basis and all 98,280 short-line representatives from the retained files, checking integrality, distinct quotient labels and raw squared length 32. A raw vector `v` corresponds to the physical lattice vector `v/sqrt(8)` of squared norm four.

For a selected body diagonal with endpoints u and u+111 (binary addition), the two vertex stars are the disjoint four-element sets

\[
S_u=\{u,u+e_1,u+e_2,u+e_3\},\qquad S_{\bar u}.
\]

The 8-dimensional matrix M_u acts on each star by half of `D(2I_4-J_4)`, where D negates the central vertex's row. Define

\[
O_u=I_3\otimes M_u.
\]

The four matrices for u=0,1,2,3 agree entry-for-entry with CP12's stored matrices (integer numerators with denominator two). The equation `(2O)^T(2O)=4I` and `(2O)^3=8I` checks orthogonality and cube identity. The lattice-basis matrix `B^{-1} O B` is integral with determinant one. Therefore each is a lattice automorphism, not only a permutation of an enumerated set. All 98,280 short lines are also explicitly transformed and matched up to sign for each operator. Spatial cube rotations conjugate the first matrix to all four, and only to these four, by direct matrix comparison. This orbit statement concerns the lattice matrices; independently chosen phase lifts need not obey the same exact conjugation identity.

## 2. Explicit spin lift and the phase correction

Retain the CP09 hyperbolic coordinates r=(a,b) in F2^12 × F2^12. Write signed Pauli operators as

\[
P(a,b)e_t=(-1)^{b\cdot t}e_{t+a},\qquad
P(a,b)P(c,d)=(-1)^{b\cdot c}P(a+c,b+d).
\]

The quotient map induced by O is obtained by applying O to the 24 retained hyperbolic basis lattice vectors and reducing modulo twice the lattice. Its images are independent singular vectors with the original hyperbolic polar matrix. Sending the 24 Pauli basis generators to their positive representatives thus defines a signed extraspecial automorphism phi.

The transformed Z-generators commute and square to one. Project a coordinate basis vector onto their simultaneous +1 eigenspace, trying seeds in order, using successive factors `(I+P(r_j))` and primitive integer gcd normalization. The first nonzero result is the origin column v. Its normalized length is four in the integer numerator convention. Build column t by applying the transformed X-generators indexed by the set bits of t to v/4. Each of the four resulting matrices T has exactly 16 nonzero entries per column, each ±1/4. The intertwining relations for all 24 Pauli generators and the full sparse Gram matrix are explicitly checked. The phase choice is initially arbitrary, not geometrically forced.

For each T, its cube is a nonidentity signed Pauli. The four exact signed labels `(r, sign bit)` are (2359296,0), (11407360,1), (4718592,1), (16721920,1), in the order u=0,1,2,3. These are important negative controls: the naive positive-generator choice is not itself order three. Since a signed Pauli has order dividing four, T^12=I. Correct the lift by taking

\[
S_u=T^4=T^3T.
\]

This retains O_u as the lattice operator (O_u^4=O_u) and gives S_u^3=I. The corrected intertwining, full Gram, and exact cube are checked again for every operator. The JSON preserves the corrected signed generator images and integer origin column; these uniquely reconstruct the complete chosen matrix by the indicated method (using the retained origin rather than reselecting a sign). A global sign convention affects the lift, and the generated subgroup result below pertains to precisely these four corrected representatives.

## 3. Full Griess action and character

Use the classical Griess space `U+V+W` with U=Sym^2(R^24), V spanned by signed short-line vectors X_r, and W=R^4096 tensor R^24. For a lattice automorphism O and matching orthogonal spin lift S, the following defines the action:

\[
A\mapsto OAO^T,\qquad X_r\mapsto \epsilon_r X_{\bar O r},\qquad w\mapsto (S\otimes O)w,
\]

where `S P(r) S^{-1}=epsilon_r P(bar O r)`. Signs are computed in the retained ordered Pauli basis. These formulas preserve the five nonzero classical trilinear types of Seysen §10.1 [1]: UUU follows from trace invariance under conjugation; UVV follows from orthogonality and the short-vector registration; VVV follows from preservation of the signed Pauli product, including its central sign; UWW follows from orthogonality and trace covariance; VWW follows from the intertwiner and covariance of the operator `I-2 lambda_r lambda_r^T`. Thus the proof of full algebra covariance is structural and conditional on the classical multiplication, not a claim to have enumerated all basis triples. The code checks all four short-line maps, all their quotient images, all 24 spin-generator identities for both initial and corrected lifts, and 100 selected nonzero VVV coefficients. The last count comes from a deterministic sample, not an exhaustive VVV test.

For all four lifts the trace of O is 6, the trace of its square is 6, and the trace of S is 64. The symmetric-square trace is therefore `(6^2+6)/2=21`. The signed fixed short-line trace is 378, computed from the complete short-line image and sign arrays. The tensor trace is `64*6=384`. The trace on the irreducible complement of the unit is

\[
21+378+384-1=782.
\]

The nonidentity order is three; hence all four are class 3A by the standard Monster character table [2], as used in CP09. This is an exact trace calculation with imported class identification, not a new determination of the character table. All four move the quotient label of the standard x_Omega involution to a nonzero different label, so, although they centralize the classical central involution x, none normalizes the standard Klein four-group F. This property is checked on each induced signed action.

## 4. How much do the four operations generate?

### 4.1 Lattice group

Because O_u repeats M_u in all three blocks, a faithful representation of their lattice group is eight-dimensional. Enumerate its closure by multiplication with the four integer numerators; every resulting matrix continues to have denominator dividing two. There are exactly 96 distinct matrices. Their orders have histogram

| order | count |
|---:|---:|
| 1 | 1 |
| 2 | 19 |
| 3 | 32 |
| 4 | 12 |
| 6 | 32 |

The elements of 2-power order form a subgroup of order 32. Its centre is `{I,-I}`, all pairwise commutators lie in that centre and at least one commutator is nonidentity. Its quotient by the centre is elementary abelian, since all element squares lie in the centre (this follows also from the checked commutator relations and the extraspecial group characterization). The subgroup is extraspecial, plus type by its 19 nonidentity involutions. It is normal as the set of 2-power elements is invariant under conjugation, and the index-three quotient splits by any one of our order-three generators. Thus the group is of shape `2_+^(1+4) : 3`. This is the group of the four specified lattice matrices, not the full Conway group.

### 4.2 Phase kernel and lifted group

Build a breadth-first section of the 96 lattice elements, carrying the signed automorphisms of the Pauli basis along each section word. For an edge to an already visited lattice element, compare its actual signed map to the selected section. The quotient action agrees and the difference is conjugation by a uniquely specified Pauli label. There are 289 such non-tree transitions, checked on all 24 generators. The span of their labels, closed under all four quotient actions, has rank 13 over F2. This is exactly the signed-action kernel: the transition defects generate the kernel by the Schreier argument, and conjugating them and taking products corresponds to taking the invariant linear span. It is not an upper-bound estimate. The JSON retains a basis and the witness labels 1019272 and 5478966 with nonzero symplectic pairing.

At the level of actual spin matrices that pair gives a scalar minus identity by its commutator. Since two orthogonal real intertwiners of the same full Pauli action differ only by a scalar ±1, the spin kernel over the 13-dimensional signed kernel has size exactly two. Hence the group of pairs `(O,S)` has order

\[
96\cdot 2^{13}\cdot 2=1,572,864.
\]

In the classical Griess action the kernel of the pair representation is the simultaneous sign pair `(-I,-I)` (besides identity): U requires O=±I and the W action then forces S to have the same scalar sign. The section above -I has nontrivial Pauli conjugation label 719141, outside the rank-13 kernel. No lift of -I in this generated pair group can have scalar spin action. Thus the simultaneous sign pair is not present, and **1,572,864 is also the exact Griess image order of the four selected lifts**, conditional on the classical representation. Adding all of Qx instead gives the full inverse image of their Conway image; these are different groups and should not be conflated.

## 5. Larger lattice images and an invariant three-block frame

For each coordinate block use all 240 E8 roots in scaled integer form: 112 with two nonzero entries ±2, and 128 with entries ±1 and an even number of negatives. The 720 resulting vectors span R^24, so their permutation action is faithful for the lattice transformations preserving this set. The executable computes exact stabilizer-chain orders in this action.

| Lattice generators | Order in Co0 | Image in Co1 | Full inverse image after adjoining Qx |
|---|---:|---:|---:|
| Four nearest operators | 96 | 48 | 1,610,612,736 |
| Also proper cube rotations | 576 | 288 | 9,663,676,416 |
| CP09 coordinate group only | 576 | 576 | 19,327,352,832 |
| Nearest operators and CP09 coordinate group | 14,155,776 | 7,077,888 | 237,494,511,599,616 |

The middle column is obtained by quotienting by minus identity only when it belongs to the computed lattice subgroup. The final column uses the classical centralizer extension by the extraspecial group of order 2^25; it is the order of the generated group **with all Qx adjoined**, not the order of an arbitrary selection of lifts. These calculations use the faithful root set and exact permutation stabilizers, not a census of the huge centralizer.

The more explanatory observation is that every one of these operators preserves the unordered set of the three eight-coordinate blocks. Let E_j be the orthogonal projector onto block j. In the Griess algebra normalization of CP05 and [1],

\[
e_j=E_j/4,\qquad e_i*e_j=\delta_{ij}e_i,\qquad e_1+e_2+e_3=\mathbf 1.
\]

These are three orthogonal idempotents. Every nearest lift fixes them, the coordinate and spatial symmetries permute them, all extraspecial actions fix them, and the classical triality fixes each diagonal U basis element and hence fixes them. Consequently all those transformations generate a group preserving the two-dimensional space of traceless linear combinations of these three idempotents. The full Monster acts irreducibly on the 196,883-dimensional unit complement. It cannot preserve this nonzero proper subspace. This proves that **even the four nearest-sextet lifts, all 576 coordinate symmetries, all extraspecial actions and classical triality together generate a proper subgroup of the Monster**. This conclusion does not need the precise order of the generated subgroup after triality.

### 5.1 Joint multiplication eigenspaces

Using CP05's product formulas, multiplication by e_j acts diagonally in the standard basis. On U, the eigenvalue is `(indicator(i in j)+indicator(k in j))/2` for symmetric basis pair (i,k). On V it is `||lambda_r restricted to block j||^2/4`, and on W it is `1/4+indicator(tensor coordinate in j)/4`. All three multiplications commute; their eigenvalues sum to one because their sum is the unit. Exact enumeration gives

| Joint eigenvalues (including permutations of the pattern) | multiplicity for each distinct permutation |
|---|---:|
| (1,0,0) | 156 |
| (1/2,1/2,0) | 1,984 |
| (1/2,1/4,1/4) | 63,488 |

In particular `3*(156+1984+63488)=196884`. The three pure-block subspaces are algebras: each is the 36-dimensional symmetric-matrix sector within the block plus the 120 short-line directions supported entirely in that block. Their short lattice vectors are exactly the norm-four roots of sqrt(2) E8 (the raw vectors divided by two give the integer E8 root realization used above). The product of elements from distinct pure blocks is zero. Within each block, the 120 short-line labels span a totally singular rank-eight space of the Pauli quotient; a commuting involution basis produces a sign convention with trivial multiplication cocycle there. For distinct root lines a nonzero short-line product occurs precisely at absolute physical inner product two. The resulting short-line term stays within the block. The script checks all ordered distinct within-block pairs (42,840), their 20,160 nonzero products and sign relations, and 43,200 cross-block pairs. Thus we have the direct sum of three 156-dimensional subalgebras, with dimension 468 and unit e_1+e_2+e_3. Their presence is consistent with classical E8-related Griess/VOA algebras; the specific registration is the object of this calculation. It would be incorrect to identify the whole 196,884-dimensional Griess algebra with these 468 dimensions.

## 6. A small action revealing the role of triality

The local subalgebras contain two explicit families of idempotents. With lambda_r a short vector of norm squared four and X_r its signed basis element, the root family is

\[
a_r^\pm=\lambda_r\lambda_r^T/32\pm X_r/8.
\]

There are 240 per block. Their idempotence follows directly from the matrix/short-line products of CP05. The other family is

\[
b_\chi=E_j/64+\frac1{64}\sum_{r\text{ short in }j}\chi(r)\eta(r)X_r,
\]

where eta is the sign convention from the commuting singular basis, and chi runs over all 256 characters of its rank-eight space. To verify the square, the exact root-outer-product sum is `sum lambda_r lambda_r^T =60 E_j`, and for each r there are 56 ordered pairs of distinct short labels adding to r. The matrix part of the square is `(4+60)E_j/64^2`; the short-line part has coefficient `(8+56)chi(r)eta(r)/64^2`. Both equal the original coefficients. These 496 explicit idempotents per block agree with the familiar root/character families of the scaled E8 setting [3]. We do not independently prove the VOA identification, that these exhaust all idempotents, or any classification of their stabilizer in the Monster.

All 1,488 vectors are distinct and span the 468-dimensional direct sum: the root differences span V, while sums span the symmetric blocks (exact rank 108 for the matrix sums). We reconstruct classical triality on these 468 coordinates from CP10's source sign dictionary, check its order and metric preservation exactly, and compare its images of all 1,488 vectors to the set. The four nearest lifts, the six CP09 coordinate generators and the 24 Pauli generators likewise permute this set. Thus the induced permutation action is faithful on the image of the restriction to the 468-dimensional algebra, though not necessarily faithful on the full Monster subgroup. Exact stabilizer-chain results for that image before classical triality:

| Generators | Restriction image order | Number of orbits |
|---|---:|---:|
| Nearest only | 3,072 | 45 |
| Also CP09 coordinate lifts | 1,811,939,328 | 5 |
| Also all Qx | 7,247,757,312 | 4 |
| Also classical triality | not computed | 1 |

The last group is transitive on all 1,488 idempotents, by explicit orbit calculation; its order is divisible by both 1,488 and 7,247,757,312. Therefore it is at least their least common multiple, 224,680,476,672. This is only a lower bound for the restriction image, not an exact order. The deterministic stabilizer-chain computation of the final large restriction did not complete within the attempted run; the final executable deliberately performs only its orbit census. The proper-subgroup theorem in §5 is independent of this computational limitation. The kernel on the other 196,416 dimensions remains uncomputed. No unproved claim about an orthogonal-group identification or full frame stabilizer is made.

## 7. Breaking the frame, and the original Monster question

Recheck CP10's selected affine complement translation: it preserves all 4,096 Golay words but moves 16 coordinates across the three blocks. Adjoining it to the six 576-group coordinate generators yields exact permutation order 244,823,040, the full Golay coordinate group M24. This is a concrete frame-breaking witness. Together with the classical normalizer-presentation deduction of CP10, the full Qx, the lifted M24 and tau generate the standard four-group normalizer N0. Each new nearest lift is in Gx0 outside N0, as proved in §3. By the classical subgroup maximality results in [1], adjoining **any one** of them to those N0 generators yields the full Monster. Thus one can use a closest-sextet operator derived from the cube registration in place of the nonmonomial operation selected in CP10's search. This is a conditional generating-set substitution, not a new independent group-existence theorem.

The strong negative result is that changing connections among stars within each of the three original coordinate blocks, even with all the identified phase, extraspecial and triality operations, does not suffice. The unordered triple of idempotents is an invariant that must be broken. Conversely the one specified coordinate extension suffices when all the other classical generators are available. The remaining research problem is to identify exact geometrically specified interactions that genuinely mix the three blocks, rather than to continue accumulating operations that conserve them. It would be useful to analyze the smallest frame-breaking interaction under a stated locality/geometry constraint and whether native TriOctagon or the connected-cell rewiring equations constrain such an interaction. Neither an autonomous frame-breaking rule nor a connection to a physical unbounded curved vesica packing has been derived here.

## 8. Reproducibility and limits

Run `python -B monster_nearest_lift_experiment.py` from the extracted archive, with NumPy, SciPy and SymPy installed. It reads the three input JSONs named at the top of the script and writes `monster_nearest_lift_results.json`. Inputs are individually hashed in the output. All principal matrices are exact integer numerators or SymPy rationals. Random choice is used solely in the reproducible selected VVV comparisons, with fixed seeds 1400+u; it is not used to estimate group orders. Sparse Gram and intertwining equalities are exact integer comparisons. For finite permutation orders we use SymPy's deterministic stabilizer chains. The check counts are scoped in the JSON; counts of component/column comparisons are not independent theorem counts. No external `mmgroup` cross-check or independent review was carried out. The classical basis, multiplication normalization, phase choice, Golay and lattice registration and imported maximality theorems remain explicit assumptions. CP14 does not derive the Monster's necessity from the continuous equations.

## References

[1] Martin Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5 (2025), especially §§6, 9, 10 and introduction. https://arxiv.org/html/2002.10921v5 . The HTML text, including §10.1, was consulted in this checkpoint. It supplies classical representation and group facts, not the finite computations of this work.

[2] Terry Gannon, *Moonshine Beyond the Monster*, chapter 7, Table 7.2, https://doi.org/10.1017/9781009401548.008 . The character values are retained from the CP09 source check; CP14 computes the traces in our current registration rather than repeating the published table verification. See also Breuer, Magaard and Wilson, *Verification of the conjugacy classes and ordinary character table of the Monster*, Journal of Algebra 703 (2026), DOI 10.1016/j.jalgebra.2025.09.034.

[3] C. H. Lam, S. Sakuma, H. Yamauchi, *Ising vectors and automorphism groups of commutant subalgebras related to root systems*, Math. Z. 255 (2007), 597–626, https://arxiv.org/abs/math/0507371 , DOI 10.1007/s00209-006-0034-y. Classical E8-related context; no claim that the 496-vector construction is novel. Our explicit finite idempotent construction is verified by the product formulas above.

Internal sources: CP05 Griess products; CP09 hyperbolic basis and signed lifts; CP10 classical triality dictionary and frame-breaking M24 extension; CP12 four nearest-sextet operators. The archive preserves the earlier research, including their stated limits and negative results.
