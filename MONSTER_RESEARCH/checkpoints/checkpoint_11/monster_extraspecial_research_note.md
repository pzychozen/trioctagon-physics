# Monster research — checkpoint 05
## The extraspecial action, full Griess basis products, local generation and a geometric 3C element

3 December 2026 · exploratory mathematics · continuation of checkpoint 04

**Result.** Keeping the previously selected cube-registered Golay code, we construct an exact integral Leech basis, its binary quadratic quotient, and an explicit 4096-dimensional real signed-translation representation. We obtain sparse formulas for every basis product of the classical unital Griess algebra in a newly chosen hyperbolic sign convention. We prove that the preceding 852-dimensional sector, together with a single uniform spin-vector tensor, generates all 196,884 dimensions. A localized tensor seed instead gives a closed 876-dimensional sector. Separately, we extend the 852 sector to a 924-dimensional subalgebra with an explicitly verified restriction of classical triality. A lift of the geometric 120-degree cube rotation is an orthogonal automorphism of the entire reconstructed algebra, with character −1 on the 196,883-dimensional summand; it is therefore a Monster 3C element, not the classical 3A triality.

These are conditional structural results using classical coding and Griess requirements. They do not derive those requirements from the native TriOctagon recurrence, establish novelty, or explain the necessity of the Monster without imported mathematical constraints. The full triality map in the new gauge and the full Conway-group action are not implemented in this checkpoint. No repository file was changed.

## 1. Preserve the construction and its coordinate meaning

The input is the checkpoint-01 branch with cube diagonal `[0,7]`, handedness `−1`, and three eight-coordinate blocks indexed by `(axis,vertex)`. We reconstruct its code from the saved `D_basis` rather than loading a different standard Golay instance. The weight distribution and self-duality are rechecked. Checkpoint 04's oriented spherical graph is likewise reconstructed by signed cross products; its 36 edges are the same-start triangle edges and reverse-arc links. These coordinates are independent labels in a 24-dimensional Euclidean carrier. The physical directions/points used to register them do not themselves span 24 spatial dimensions.

The present work does not modify the separate proposed unbounded lens web. In particular, its local edges do not yet carry the global Golay conditions. We use the finite spherical carrier where the code has already been registered.

## 2. Recovering the quadratic quotient from the actual lattice

Use integer coordinates `v` with physical vector \(\lambda=v/\sqrt8\). The classical code-construction lattice is specified by a common parity \(m\in\{0,1\}\), a codeword \(d\in G\), and

\[
v_i\equiv m+2d_i\pmod4,\qquad \sum_i v_i\equiv4m\pmod8.
\]

This is the convention in Seysen, §6.1, printed page 14. Construct an integer generator matrix from

- twice each of the twelve binary code basis words, taken as integer vectors;
- the vectors \(4(e_i-e_{23})\) for \(i<23\) and \(8e_{23}\), which generate four times the even-sum integer lattice;
- the odd vector \((-3,1,\ldots,1)\).

These satisfy the congruences. Hermite normal form yields a square integer basis \(B\), with

\[
|\det B|=8^{12}=2^{36},\qquad J=B^TB/8,\qquad \det J=1.
\]

The index of the congruence lattice is also \(2^{36}\): modulo eight there are two choices of common parity, \(2^{12}\) codewords, and \(2^{23}\) lifts satisfying the sum condition, out of \(8^{24}=2^{72}\) classes. Thus the computed lattice equals the specified one, not merely a proper sublattice. The exact Gram matrix is integral with even diagonal.

For completeness, there is no smaller nonzero squared norm than four. In the even case a nonempty residue codeword has at least eight entries of absolute value at least two; with the zero residue word all coordinates are multiples of four and the sum condition prohibits exactly one nonzero entry of size four. In the odd case all 24 coordinates contribute at least one to the raw squared norm; if they are all ±1, the doubly-even weight condition makes the sum divisible by eight, contrary to the odd sum condition. At least one magnitude three is necessary. In each case the smallest possible raw squared norm is 32. The three equality cases are exactly the pair, octad, and odd families enumerated below.

On \(L/2L\), in lattice-basis coordinates \(u\in\mathbb F_2^{24}\), define

\[
q(u)=\tfrac12 u^TJu\bmod2,\qquad b(u,v)=u^TJv\bmod2.
\]

These are well-defined because the lattice is even and integral. The polar form is nondegenerate because the determinant of \(J\) is one. This is the quadratic quotient used by the classical extraspecial group (Seysen, Theorem 6.1).

### 2.1 Twelve commuting characters from local geometric edges

The local graph supplies short vectors \(4(e_i\pm e_j)/\sqrt8\). Their quotient classes are singular and pairwise orthogonal over \(\mathbb F_2\). A connected graph supplies all difference-pair classes by adding edge differences along paths. Their rank is eleven: they describe the even cocode subspace, with dimension \(23-12=11\). The sum-pair version supplies the additional class \(8e_i\), independent of that even cocode subspace. The computation selects twelve independent classes from the actual 36 local edges with both pair signs available. The selected coordinates, edge IDs and signs are serialized in the result. Restricting to difference-pairs alone gives rank eleven, an important negative control.

This constructs a maximal totally singular subspace \(Z\) of dimension twelve. Choose a dual singular basis \(x_i\) by exact binary elimination and adjustment by the \(z_i\) basis vectors. First impose \(b(x_i,z_j)=\delta_{ij}\). Adding \(z_i\) if needed makes \(q(x_i)=0\); adding an earlier \(z_j\) cancels an unwanted \(b(x_i,x_j)\). The result has zero pairings within each of the two sets. This is a choice of hyperbolic coordinates, not an additional geometric direction in physical space.

Write a quotient vector as \(r=(a,b)\), with two 12-bit indices. Its square form is \(q(r)=a\cdot b\). The input basis and the forward and inverse hyperbolic maps are retained. The first set of twelve indices will translate spin states; the second will act as characters. We verify the quadratic coefficients in the lattice basis, so the identity holds for all binary vectors, not just for the short-vector sample.

## 3. The extraspecial group and its representation

Let \(S\) have orthonormal basis \(e_t\) for \(t\in\mathbb F_2^{12}\). Define the real signed permutation operator

\[
P(a,b)e_t=(-1)^{b\cdot t}e_{t+a}.
\]

Direct substitution yields

\[
P(a,b)P(c,d)=(-1)^{b\cdot c}P(a+c,b+d),\quad
P(r)^2=(-1)^{q(r)}I.
\]

The commutator sign is \((-1)^{a\cdot d+b\cdot c}\). The group of both signs of these operators has order \(2^{25}=33,554,432\); its center consists of \(\pm I\), since the polar form is nondegenerate. It is the plus-type extraspecial group: each coordinate pair supplies the two involutions of a dihedral group of order eight, with the common central sign identified. This associative group is distinct from the nonassociative Parker loop of checkpoint 03.

The representation is faithful. Distinct projective labels have different translations or character functions. Trace vanishes on every nonidentity projective label (nonzero translations have no diagonal entries; a nontrivial character sums to zero). Thus the \(4096^2\) operators are orthogonal for the Hilbert–Schmidt inner product and span the full real endomorphism space of \(S\). The representation is irreducible. Its dimension is \(2^{12}\); this follows from the twelve hyperbolic pairs, not from taking 4096 unrelated coordinates.

By the classical extraspecial relations and the Leech quotient identification in Seysen §§5.3, 6.1 and 9.3, this is the required real irreducible representation up to isomorphism. To see the freedom in signs, lift the hyperbolic bases to involutions of the source group. Their commutation relations are the displayed ones; independently choosing the central sign of each lift gives a presentation isomorphism. On the chosen Lagrangian, use the source's commuting pair-cocode lifts and the common \(x_\Omega\) lift, so the pair sector agrees with checkpoint 04. Other short-line lifts are selected by this hyperbolic gauge. We do not claim to have computed every sign relative to Seysen's original Parker-loop basis; his complete triality formula cannot simply be copied into our labels without that conversion.

### 3.1 Short elements and their shifts

The exact census of all antipodal minimal vectors now also computes their quotient classes. All 98,280 classes are distinct, singular and nonzero. Their translation-index multiplicity is:

| Short lines for a given translation index | Number of translation indices | Family |
|---:|---:|---|
| 552 | 1 | Pair lines, translation zero |
| 64 | 759 | Octad lines |
| 24 | 2,048 | Odd lines |
| 0 | 1,288 | None |

The family identification follows from the raw parity and mod-four residues: the pair Lagrangian is exactly the zero-code-residue even subspace of the quotient, and the translation labels are its cosets. It distinguishes even octad residues up to complement, and odd residues up to complement. For the type-I pair signs, all positive lifts multiply according to the source cocode rule, including the three-pair triangle identity. The sum-pair class differs from the difference-pair class by the same \(8e_i\) class for every pair. All 24 odd vectors with one −3 and 23 ones lie at a common nonzero translation index; this slice will be important for triality below.

## 4. The full unital algebra in sparse basis form

Write \(U=\operatorname{Sym}^2\mathbb R^{24}\), \(V=\langle X_r:r\text{ short}\rangle\), \(W=S\otimes\mathbb R^{24}\). We take the real Euclidean norms of the classical construction: Frobenius on symmetric matrices, orthonormal short-line lifts, and the product inner product on tensors. For each short label use its raw representative \(v_r\) and set \(\lambda_r=v_r/\sqrt8\), \(\|\lambda_r\|^2=4\).

The source defines the multiplication through its five symmetric trilinear restrictions (Seysen §10.1, equations 10.1.3–10.1.7). Contracting each with the declared inner products gives the following complete basis product rules. The signs in the \(V\) sector use our chosen extraspecial representatives.

\[
A*A'=2(AA'+A'A),\qquad A*X_r=(\lambda_r^T A\lambda_r)X_r,
\]
\[
X_r^2=\lambda_r\lambda_r^T,\qquad
X_r*X_s=\begin{cases}(-1)^{b_r\cdot a_s}X_{r+s}&r\ne s,\ r+s\text{ short},\\0&r\ne s,\ r+s\text{ not short}.\end{cases}
\]

Define \(F(A)=A+\operatorname{tr}(A)I/8\) and \(K_r=I-2\lambda_r\lambda_r^T\). Then

\[
A*(e_t\otimes v)=e_t\otimes F(A)v,
\quad X_r*(e_t\otimes v)=\tfrac18 P(r)e_t\otimes K_rv.
\]

The remaining tensor-tensor product has no tensor component. Its symmetric-matrix component is

\[
\delta_{t,s}\left(\frac{vw^T+wv^T}{2}+\frac{v\cdot w}{8}I\right),
\]

and the coefficient of each \(X_r\) is

\[
\frac18\langle P(r)e_t,e_s\rangle\, v^TK_rw.
\]

This gives the five trilinear types UUU, UVV, VVV, UWW, VWW; all other types vanish. The unit is \(I/4\). The algebra is commutative, but not assumed associative or a Jordan algebra outside U. The factor \(K_r\) is **not an orthogonal reflection** in this normalization: its eigenvalues are −7 on the short-vector line and +1 on its 23-dimensional perpendicular, hence its trace is 16. Its inverse is \(I-(2/7)\lambda_r\lambda_r^T\). The earlier note's raw norm convention is preserved; using unit-normalized short vectors here would give the wrong multiplication.

The executable `basis_product32` supplies every basis product on demand in this gauge, returning sparse integer coefficients scaled by 32. Inputs are `('U',i,j)` for \(i\le j\), `('V',packed_quotient_label,0)`, or `('W',spin_index,i)`. The off-diagonal U basis is \(e_ie_j^T+e_je_i^T\). Quotient indices are packed as `a | (b << 12)`. A caller may use `runpy.run_path` after setting the working directory or script path; initialization executes the verification. This is a research script, not an optimized library or a general dense-vector multiplication API.

### 4.1 Short-line multiplication has a geometric selection rule

Two distinct short lines have nonzero VVV product exactly when their representatives have absolute inner product two. Indeed, with norm squared four, minimality excludes an absolute inner product three. At inner product ±2, their appropriately signed sum has norm squared four and the correct quotient label. At absolute inner product one, the sum class is nonsingular. At zero, if their sum of squared norm eight were congruent to a short vector \(u\), both half-sum and half-difference with \(u\) would be nonzero lattice vectors and the sum of their squared norms would be six, violating the minimum four. This establishes the criterion for all distinct lines.

The second and fourth moments computed in checkpoint 04 yield the exact number of neighbours. For a fixed short line, excluding itself,

\[
n_1+4n_2=65520-16,\qquad n_1+16n_2=120960-256.
\]

Thus \(n_2=4600\), \(n_1=47104\), and the remaining \(46575\) lines have inner product zero. The selection rule depends on the Euclidean short-vector geometry, not on which signs were chosen. The signs themselves come from the extraspecial multiplication. We enumerated complete adjacency rows for 72 representatives, 24 from each family, and checked the signed sum/difference witness and all nonzero products on those rows. The general proof, not an exhaustive 98,280-squared computation, covers the rest.

### 4.2 Extraspecial covariance

An element \(g\) of the extraspecial group acts trivially on U, by \((-1)^{b(g,r)}\) on \(X_r\), and by its orthogonal signed permutation on the spin factor of W. The identity for conjugating \(P(r)\) supplies VWW covariance. UVV is invariant because the two signs in a nonzero term cancel; VVV is invariant by bilinearity of the commutator pairing and \(r+s+t=0\); UUU and UWW are invariant because the matrix sector is fixed and the spin inner product is preserved. This is a proof for the five forms. Tests on all 24 group generators and all 98,280 short labels confirm the conjugation sign. The full Conway extension is a separate task.

## 5. A constructive generation theorem, and its negative control

Let \(\mathcal A_0\) be the 852-dimensional subalgebra from checkpoint 04 (the symmetric component and all 552 pair lines). Choose the twelve pair-line generators in §2.1. Their spin actions are diagonal character operators, but their multiplication actions on W also contain \(K_r/8\).

We can remove this vector factor using U alone. For any symmetric \(L\),

\[
F^{-1}(L)=L-\frac{\operatorname{tr} L}{32}I.
\]

For a chosen pair line, take \(A_r=F^{-1}(K_r^{-1})\). If \(L_x\) denotes multiplication by \(x\), then on W

\[
8L_{A_r}L_{X_r}=P(0,b_r)\otimes I.
\]

Each such composition preserves any subalgebra already containing the required U and V elements. Starting with a **single vector**

\[
w_0=\left(\sum_{t\in\mathbb F_2^{12}}e_t\right)\otimes e_0,
\]

the projectors \((I\pm P(0,b_r))/2\) separate its twelve binary character labels. Since the labels span the character space, repeated projection recovers all 4096 individual spin-state tensors with spatial coordinate \(e_0\). U then supplies all 24 coordinate directions, so the entire 98,304-dimensional W is generated.

We can extract all of V without guessing a multiplication sign or using a generic spectral-separation parameter. For each translation \(a\) and spin state \(t\) put

\[
D_{a,t}=\sum_{i=0}^{23}(e_t\otimes e_i)*(e_{t+a}\otimes e_i)-4\delta_{a,0}I.
\]

By the tensor-product rule and \(\operatorname{tr}K_r=16\),

\[
D_{a,t}=2\sum_{b:(a,b)\text{ short}}(-1)^{b\cdot t}X_{a,b}.
\]

Character orthogonality gives the explicit inversion

\[
X_{a,b}=\frac1{8192}\sum_t(-1)^{b\cdot t}D_{a,t}.
\]

This proves

\[
\langle\mathcal A_0,w_0\rangle_{\rm alg}=U\oplus V\oplus W,
\qquad \dim=196884.
\]

The proof uses real linear combinations and sequential algebra multiplication, not physical propagation or an assertion that the full set of states fits into the original three-dimensional carrier. With checkpoint 04, it is a presentation by the two colors of 36 geometric edge generators and one additional tensor seed (73 supplied elements, not claimed minimal). The seed has support on all 4096 spin states; its equal-weight product form is simple but not geometrically local in spin space. The exact inverse formulas and sign-projector support partition were executed. All 4096 translation rows were checked using integer Walsh transforms of marked coefficients, with direct sparse multiplication/trace witnesses in thirteen rows. These checks validate the extraction rule; they are not a claim of materializing all intermediate algebra vectors of the generation proof.

**Negative control:** replacing the uniform seed with one single spin basis state gives only \(852+24=876\) dimensions. Pair lines have zero translation and preserve that spin state. Tensor products at equal spin labels return only U and the same pair sector. The U action generates the full 24-vector fiber, which proves equality with this closed subalgebra. In fact the generation argument for a uniform seed works for any initial vector with every spin coordinate nonzero. The choice of seed is additional information, not forced by the geometry.

## 6. Two different order-three actions

### 6.1 The geometric rotation is a 3C element

Retain the simultaneous cyclic permutation of the three spatial axes and the cube-coordinate bits. Its action on the registered 24 coordinates is eight disjoint 3-cycles. It preserves the selected Golay code and the arc graph; both assertions are checked exactly. It therefore permutes the raw lattice coordinates and induces a quadratic-form-preserving map on \(L/2L\). It preserves the pair Lagrangian.

In hyperbolic coordinates write this induced map as

\[
(a,b)\longmapsto(Aa,Ca+Db),\quad D=A^{-T}.
\]

Here A,C,D denote binary blocks, unrelated to the earlier real symmetric-matrix variable. The form \((a,t)\mapsto (Ca)\cdot(At)\) is symmetric alternating, because the map preserves \(q\). Choose its binary quadratic refinement \(f\) with zero linear coefficients initially. Then \(T e_t=(-1)^{f(t)}e_{At}\) intertwines the projective extraspecial operators, up to central signs. Direct evaluation gives \(T P_r T^{-1}=(-1)^{f(a_r)}P_{Sr}\). In the chosen basis, the first lift has a nontrivial linear residual sign after three iterations. Replacing T by \(T^4\) retains the quotient map and gives exact order three; equivalently, add the computed residual character to f. The residual and correction were computed on all 4096 states, and the corrected intertwiner tested for all 24 generators on every spin basis state. This is an explicit choice of lift, not a native phase law.

Let \(O\) denote the original coordinate permutation matrix. The full algebra transformation is

\[
A_0\mapsto O A_0 O^T,\quad X_r\mapsto(-1)^{f(a_r)}X_{Sr},\quad w\mapsto(T\otimes O)w.
\]

All five trilinear forms are preserved: the U formulas follow by orthogonality; each short vector maps to its new representative up to antipodal sign; VVV signs follow from the conjugated group multiplication; VWW from conjugation and \(K_{Sr}=OK_rO^T\); UWW from the tensor-product inner product. This is a proof of a full algebra automorphism for this constructed lift, with selected VVV row checks and exhaustive short-vector coordinate registration. It does not require an exhaustively computed full multiplication matrix.

The trace on U is zero because the coordinate permutation fixes neither a singleton nor an unordered pair. The trace on W is zero since \(\operatorname{tr}O=0\). There are no fixed antipodal short lines: pair and octad supports have sizes 2 and 8, not multiples of three, and every odd short vector has a distinguished coordinate of magnitude three. These statements were also checked for the full 98,280 census. Therefore

\[
\operatorname{tr}_{196884}(T_{\rm full})=0,\qquad
\operatorname{tr}_{196883}(T_{\rm full})=-1.
\]

By the established theorem identifying the orthogonal automorphism group of the Griess algebra with the Monster, this nonidentity order-three automorphism is a Monster element. The published three order-three character values in degree 196,883 are 782, 53 and −1 for 3A, 3B and 3C, respectively (Gannon, Table 7.2; visually verified). Thus the particular lifted geometric rotation is **class 3C**. This is a class identification in the classical algebra, not a new conjugacy class or an identification of the native recurrence with that element. The previous checkpoint's classical triality has trace 782 (3A). These two order-three actions cannot be conjugate in the Monster. Having a shared 120-degree/cyclic interpretation is not enough to equate them.

### 6.2 A 924-dimensional slice of actual triality

In the classical formula (Seysen 8.1.3 and 10.3.3), the short line with raw vector \(v_i=\mathbf1-4e_i\) is cycled with \(1^-\otimes e_i\) and \(1^+\otimes e_i\). In our gauge the 24 lines \(X_i\) have the same nonzero translation \(a_*\); the two spin basis vectors are \(e_{a_*}\) and \(e_0\). Their eigenvalues on the pair-cocode lifts agree with the source (all difference-pairs +; sum-pairs − on \(e_{a_*}\), + on \(e_0\)). The \(X_i\) lifts are coherent, since their square signs and pair products agree with the commuting source \(x_i\) lifts. Consequently the restriction can use the displayed cyclic action without an unresolved sign choice on this slice.

Take the 852 sector and add 24 odd lines \(X_i\), 24 tensors \(Y_i=e_{a_*}\otimes e_i\), and 24 tensors \(Z_i=e_0\otimes e_i\). It is closed: translations 0 and \(a_*\) form a binary subspace; the only short labels in it are precisely the pair lines and the 24 specified odd lines. The sparse product implements closure explicitly for all mixed pairs. On this sector,

\[
D_i\to D_i,\quad A_{ij}\to B_{ij}\to C_{ij}\to A_{ij},\quad X_i\to Y_i\to Z_i\to X_i.
\]

The 852-by-852 table is inherited from checkpoint 04. All products with first argument one of the 72 added basis elements and second argument any of the 924 were executed in the triality-adapted basis, and reverse commutativity checked. Together with the inherited table these cover 853,776 ordered pairs. The new first-argument-extra table has 66,528 entries (127,872 distinct newly covered ordered pairs when reversed duplicates are counted only once). Thus this is a 924-dimensional triality-invariant subalgebra, not an assertion of full 196,884-dimensional triality verification.

### 6.3 What actually constrains the tensor coupling?

The preceding slice is already sufficient to force the two coefficients in the classical restricted ansatz \(pI+q\lambda_r\lambda_r^T\) for the VWW coupling. With the fixed U,V normalization and specified triality, compare \((X_i,X_j,B_{ij})=1\) for distinct i,j with its cycled value \((Y_i,Y_j,C_{ij})=-4q\). This forces \(q=-1/4\). Compare \((X_i,X_i,A_{kl})=1/4\) for i outside the pair k,l with \((Y_i,Y_i,B_{kl})=2p\). This forces \(p=1/8\). The two coefficients are therefore not adjustable once the ansatz and this triality are retained. This reproduces the classical normalization without fitting a full table. It is not a proof that the ansatz itself is the only possible covariant coupling.

For an additional check, the \(XYZ\) trilinear value multiplied by 32 is

\[
-1+4(\delta_{ij}+\delta_{ik}+\delta_{jk})-16\delta_{i=j=k},
\]

which is symmetric in all three indices. All \(24^3\) choices are checked. The coefficient symmetry agrees with the source's calculation in §10.3.1.

## 7. Evidence, boundaries and next target

The script ran successfully with assertions enabled. Verification is exact integer/rational arithmetic; no floating-point fit or external Monster software was used. Aggregate counts include componentwise identities, not independent theorem counts.

| Executed scope | Count |
|---|---:|
| Pauli generator compositions, each checked on 4096 states | 576 |
| Short labels under 24 extraspecial generator conjugations | 2,358,720 |
| UUU ordered U basis pairs | 90,000 |
| UVV matrix-basis / short-line scalar comparisons | 29,484,000 |
| UWW coordinate triple comparisons | 172,800 |
| VWW short-line / coordinate coefficient comparisons | 56,609,280 |
| VVV complete adjacency rows | 72 |
| VVV tested ordered pairs / nonzero signed products in these rows | 7,076,160 / 331,200 |
| Full sparse VW and WW interface witnesses | 500 each |
| Full sparse VVV interface witnesses | 576 |
| Walsh extraction rows | 4,096 |
| Direct tensor trace extraction witnesses | 13 |
| Spatial rotation generator intertwiners, each on all 4096 states | 24 |
| New mixed triality products (first argument in added sector) | 66,528 |
| XYZ coefficient symmetry | 13,824 |

Some coefficient checks are two expressions of the same source identities, rather than independent validation against another implementation. The universal algebra and symmetry conclusions use the analytic proofs. The 924 table verifies a specific source triality restriction, not the full triality dictionary. The entire product is available on demand, but the full dense table and full-group generator checks have not been attempted. No independent review or novelty search was completed. The `mmgroup` package is not installed in this environment, so there is no external oracle comparison.

The primary unanswered explanatory problem is now sharper: **why should the original geometry select these precise binary and global closure conditions?** The geometry registers the known Golay structure and supplies its local character-generating edge set; the real Griess algebra follows after adopting the classical quotient, bilinear form and product requirements. The uniform-seed theorem is a generation statement inside that algebra, not a derivation of it from spatial circle intersections. It does not imply a physical connection to an unbounded web.

The immediate technical target is to construct the full source Parker-loop-to-hyperbolic sign dictionary, lift the complete triality operator in this convention, and compare the missing Conway automorphisms with the product. The more important explanatory target is to compare independently specified native geometric operators against the binary selection conditions without fitting a code after inspecting its weight distribution. The 3A-versus-3C distinction is a concrete guard against identifying every threefold operation. Negative controls should include other eight-coordinate completions, other connected graphs, and other input seeds. The infinite lens web remains a separate construction; any algebraic connection to it requires an explicit map and closure rules.

## Sources and reproduction

1. Martin Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5, 3 June 2025, https://arxiv.org/abs/2002.10921 . Visually inspected formula pages: printed pp. 14–16, 18–21, 26, 33, 35–37. Key sections 5.3, 6.1–6.2, 7.4, 8.1, 9.3, 10.1, 10.3. Used for the lattice, group and Griess product conventions and the actual triality slice; the hyperbolic basis, generation presentation and geometric lift are the constructions here.
2. Terry Gannon, *Moonshine Beyond the Monster*, chapter 7, Table 7.2 and §7.1.1, https://doi.org/10.1017/9781009401548.008 . The three order-three character values were visually verified; this chapter also discusses the automorphism-group identification.
3. Michael Aschbacher, *Sporadic Groups*, chapter 3, https://doi.org/10.1017/CBO9780511666166 (book); chapter page https://www.cambridge.org/core/books/abs/sporadic-groups/algebras-codes-and-forms/A43F9D2B5503A5236853775E7100AF87 . Background on the Griess algebra and its automorphisms.
4. Gerald Höhn and Martin Seysen, *The Order of the Monster Finite Simple Group*, arXiv:2508.01037, https://arxiv.org/abs/2508.01037 . Background for the established automorphism-group result; not a new order calculation in this checkpoint.
5. Checkpoints 01–04, preserved byte-for-byte in the new archive. The geometry and code conventions are maintained rather than replaced. Earlier notes are historical and retain their own limitations; this checkpoint's short-vector normalization and sign gauge govern its own calculations.

Extract the archive and run with Python 3.10+, NumPy and SymPy (executed here with Python 3.13, NumPy 2.3.5 and SymPy 1.14.0):

```sh
python monster_extraspecial_experiment.py > monster_extraspecial_results.json
```

The result stores the exact integer basis, binary forward map and hyperbolic bases, selected local characters, class counts, spatial permutation, quotient action and evidence. It depends on the preserved checkpoint-01 `monster_cube_results.json` input. There is no Git write and no change to a production model.
