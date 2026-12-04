# Monster research — checkpoint 04
## Local arc interactions, the 300- and 852-dimensional algebras, and triality

**3 December 2026 · exploratory mathematical research**

This continuation retains the oriented spherical arc carrier of checkpoints 02–03, the negative-handed 0–7 branch of the cube construction, and its extended Golay code. The new user clarification concerns an unbounded continuation of a curved motif, with a sphere cap reflected through a planar cut to obtain a three-dimensional lens. The finite Monster comparison and the unbounded geometric continuation are kept as separate mathematical questions. No change to the TriOctagon repository or native recurrence is made.

**Result in brief.** The 24 spherical arcs have an exact, natural correspondence with the vertices of a regular truncated cube, when adjacent outgoing arcs and reversed arcs define the connections. A minimal kind of edge interaction, with the classical Griess normalization, generates the full 300-dimensional symmetric-matrix subalgebra from 36 local edge generators. The two-coordinate Leech vectors extend this to a closed 852-dimensional subalgebra, with a genuine order-three triality acting on three families of pair interactions. We reconstruct the product in two coordinate systems and compare every ordered basis pair. We also recover the symmetric component of all the other sectors' products, derive a short-line frame identity, and compute the actual triality on the octad sectors using exact finite Fourier transforms. The full Monster multiplication and a geometric necessity theorem for the Monster remain open.

## 1. Retain the geometry; change the way the local objects are connected

In checkpoint 02, six small-circle boundaries on the unit sphere meet at the eight points

\[
p_v=\frac{1}{\sqrt3}((-1)^{v_0},(-1)^{v_1},(-1)^{v_2}),\quad v\in\mathbb F_2^3.
\]

Each cube edge is represented by two spherical arcs, lying on different small circles. Orient the boundary of each single-covered orange patch by the sphere orientation. The two arcs over a cube edge then run in opposite directions. Each arc has a unique start and end, and the three outgoing arcs at each cube vertex exhaust its three outgoing edge directions. This gives a bijection between the established 24 face-vertex flag labels `(axis, vertex)` and the 24 directed cube edges. The script recovers this convention by signed determinants, not by fitting the new sketch.

Consider a new graph with the arcs as its vertices. Join arcs if they have the same start, or if they are the two oppositely directed arcs above the same cube edge. There are 8 groups of 3 arcs, each producing a triangle, plus 12 reverse-pair connections. Thus the graph has 24 vertices and 36 edges; it is connected and cubic (degree three). This is the graph of the classical truncated cube.

The metric realization is exact. Start from the cube with vertices \(u\in\{\pm1\}^3\). For the directed edge leaving \(u\) in coordinate direction \(j\), let its new point have coordinates equal to \(u\), except that coordinate \(j\) is replaced by \(b u_j\). At the same start, the separation between two such points is \(\sqrt2(1-b)\); points on the two opposite directed versions of the same edge are separated by \(2b\). Equality of these two lengths forces

\[
b=\sqrt2-1,\qquad \ell=2(\sqrt2-1).
\]

These are exactly the regular truncated-cube vertices: six regular octagonal faces, eight equilateral triangular faces, 36 edges and 24 vertices. The original arc labels are now attached to points with a genuine equal-edge Euclidean geometry. Exact squared-distance arithmetic in \(\mathbb Q(\sqrt2)\) confirms that the graph edges are precisely the closest pairs. Every edge lies in two of the fourteen face cycles. The usual truncated cube is classical, not a new polyhedron. The construction here is a correspondence with the earlier spherical arc registration. In particular it is not a claim that the native three-panel welded TriOctagon surface equals the truncated cube. The planar 15-degree angular drawing and the sphere's actual arc midpoints are still different realizations.

| Geometric object | Count |
|---|---:|
| Outgoing-arc triangles | 8 |
| Edges within triangles | 24 |
| Reverse-pair links | 12 |
| Local interaction graph edges | 36 |
| Arc labels / truncated-cube vertices | 24 |
| Octagonal faces (three opposing pairs) | 6 |

The new graph preserves the proper geometric cube action. Its diameter is six. There are 36, 48, 72, 72, 36 and 12 unordered pairs at graph distances one through six, respectively. Their sum is 276. The 24 coordinates below are independent *labels* with an adopted orthonormal metric; the 24 corresponding physical point vectors span at most three dimensions. This distinction is essential.

## 2. The multiplication of the 300-dimensional component

Let \(H=\mathbb R^{24}\) with orthonormal arc basis \(e_i\), and let \(U=\operatorname{Sym}^2 H\), realized by real symmetric matrices. The classical Griess form in Seysen's notation is \(4\operatorname{tr}(ABC)\) on this sector, with the Frobenius scalar product. For symmetric matrices it is symmetric in its three arguments. Contracting against the last argument gives

\[
A*B=2(AB+BA),\qquad 1_U=I/4.\tag{1}
\]

This is the scaled Jordan product, not an associative matrix algebra. In particular for rank-one symmetric tensors,

\[
(uu^T)*(vv^T)=2(u\cdot v)(uv^T+vu^T).\tag{2}
\]

This makes the geometric interaction explicit: two relationships couple by contraction of their shared coordinates. For an alternative conditional characterization, assume a commutative bilinear product on symmetric matrices such that every unit rank-one projector satisfies \(P*P=4P\), and orthogonal rank-one projectors multiply to zero. The spectral decomposition of any symmetric \(A\) into orthogonal projectors implies \(A*A=4A^2\); polarization then forces (1) for every pair. These assumptions are sufficient to determine the product, but are not forced by the circle drawing. The normalization 4 agrees with the adopted source convention.

Write \(D_i=e_ie_i^T\) and \(A_{ij}=e_ie_j^T+e_je_i^T\) for distinct \(i,j\), with unordered indices. Their norms squared are 1 and 2. Contracting matrix units gives

\[
\begin{aligned}
D_i*D_j&=4\delta_{ij}D_i,\\
D_i*A_{jk}&=2(\delta_{ij}+\delta_{ik})A_{jk},\\
A_{ij}^2&=4(D_i+D_j),\\
A_{ij}*A_{jk}&=2A_{ik}\quad(i,j,k\text{ distinct}),\\
A_{ij}*A_{kl}&=0\quad(\{i,j\}\cap\{k,l\}=\varnothing).
\end{aligned}\tag{3}
\]

The adjacent-edge contraction is particularly relevant to an unbounded web: a product extends a relationship across a shared endpoint.

### 2.1 A local generation theorem

Supply only the 36 matrices \(A_{ij}\) corresponding to the newly constructed truncated-cube graph edges. Do not supply the diagonal matrices or any nonlocal pair interactions. At each of its triangular faces the local squares give

\[
D_i=\frac{A_{ij}^2+A_{ik}^2-A_{jk}^2}{8}.
\]

Every vertex belongs to such a triangle. Along a simple graph path from \(i\) to \(k\), applying the adjacent-edge identity iteratively (with division by two) generates the direct pair \(A_{ik}\). Because the graph is connected, every one of the 276 off-diagonal matrices appears. We therefore generate all 300 independent dimensions. This is a proof of equality of generated real subalgebras, not just equality of the counts of proposed objects. It also supplies an explicit path witness of length at most six for each off-diagonal basis element.

The parity split of the original starts gives the two 12-label tetrahedral classes. Accordingly,

\[
U\cong\operatorname{Sym}^2\mathbb R^{12}\oplus(\mathbb R^{12}\otimes\mathbb R^{12})\oplus\operatorname{Sym}^2\mathbb R^{12},\quad
300=78+144+78.
\]

Cross-parity interactions multiply in pairs back into within-class interactions, and within-class elements act on the cross sector. These are subspace multiplication relations, not three independent algebras.

**Negative specificity control.** Removing the 12 reverse connections leaves eight independent three-label triangles, generating only \(8\times6=48\) dimensions. But any connected graph on at least three labels generates the full symmetric-matrix sector under (3): first generate all pairs along paths, then use the triangular square identity. The experiment verifies that even a 23-edge spanning tree of the same graph suffices. Consequently the 300-dimensional product alone does not distinguish the truncated cube, or force the Monster. The result is meaningful as a local presentation and exact registration, not a uniqueness claim. A higher-dimensional version works for any sufficiently large connected graph.

## 3. The next genuine closed sector: 852 dimensions

Use the unital Griess space \(U\oplus V\oplus W\), of respective dimensions 300, 98,280 and 98,304. The source's \(V\) is indexed by signed short elements over the Leech lattice modulo 2, with one independent coordinate per antipodal short-vector pair. Choose the norm-one representatives of the two-coordinate short-vector family

\[
\lambda_{ij}^{-}=\sqrt2(e_i-e_j),\qquad \lambda_{ij}^{+}=\sqrt2(e_i+e_j).
\]

There are \(2\binom{24}{2}=552\) such lines. In Seysen's sign convention the corresponding basis elements are \(X_{ij}\) and \(X_{\Omega\cdot ij}\), denoted \(X^-_{ij}\) and \(X^+_{ij}\) in this note. Their sign superscripts label distinct root lines, not the overall sign of a single basis vector. The cocode coordinate `ij` is the two-element support class. The two signed types have group representatives \(x_\Omega^\nu x_{ij}\), with \(\nu=0,1\); these commute, are involutions, and their unsigned product adds the pair supports modulo the Golay code and the exponent \(\nu\) modulo two. These facts are the imported source relations (5.3.3), (6.1.1), (10.1.3)–(10.1.5).

The Golay minimum distance eight makes the 276 pair cocode classes distinct, and prevents a four-element support from having a pair or zero representative. This is also checked on the retained code (10,626 four-element supports). Thus products of distinct two-coordinate short vectors have a nonzero \(V\)-component only when their supports share one endpoint; that product is another two-coordinate short-vector element. Equal representatives give the symmetric outer product \(\lambda\lambda^T\), and opposite types on the same pair multiply to zero. There is no \(W\)-component from two vectors in \(U\oplus V\). Thus \(U\oplus V_{\mathrm I}\) is closed. The source's triality dictionary identifies this subspace as \(V_A\oplus V_B\oplus V_C\oplus V_D\).

Change coordinates, keeping the diagonal \(D_i\) and the matrix basis \(A_{ij}\):

\[
B_{ij}=X^-_{ij}-X^+_{ij},\qquad C_{ij}=X^-_{ij}+X^+_{ij}.
\]

Now there is a shared diagonal and three different pair-interaction families:

\[
\boxed{852=24+3\binom{24}{2}=24+3\times276.}
\]

The product rules are strikingly compact. For a channel \(L\in\{A,B,C\}\),

\[
\begin{aligned}
D_i*L_{jk}&=2(\delta_{ij}+\delta_{ik})L_{jk},\\
L_{ij}^2&=4(D_i+D_j),\\
L_{ij}*L_{jk}&=2L_{ik}\quad(i,j,k\text{ distinct}),\\
A_{ij}*B_{ij}&=-4C_{ij},\\
B_{ij}*C_{ij}&=-4A_{ij},\\
C_{ij}*A_{ij}&=-4B_{ij}.
\end{aligned}\tag{4}
\]

Same-channel disjoint pairs and different-channel unequal pairs have zero product. The diagonal law is unchanged from (3). For example the mixed product \(B_{ij}*C_{ij}=(X^-_{ij})^2-(X^+_{ij})^2\) is exactly \(-4A_{ij}\). The coefficient and sign are from the classical short-vector product, not from an assumed parity of the spherical carrier. The other formulas follow by expanding the same old-coordinate rules; the source's (8.1.2) also requires cyclic agreement. A nonzero cross-channel interaction is tied to the *same* pair of labels, whereas two-edge propagation happens within a single channel.

The actual Monster triality \(\tau\) in this coordinate sector fixes all \(D_i\), and cycles \(A_{ij}\to B_{ij}\to C_{ij}\to A_{ij}\) while keeping the pair \(ij\) fixed. This is different from the geometric 120-degree cube rotation, which permutes the arc labels while preserving the symmetric-matrix sector. Their orders alone do not establish equality. Equations (4) make the triality action an automorphism transparently. On the closed 852-dimensional algebra, we may generate all basis elements from two sets of 36 local graph edges in different channels: their products give the third local channel, and the same-channel path construction generates the rest. Alternatively, one set suffices if the actual source triality is available as an external operation; the 300-sector product alone cannot generate a different sector. The script checks the 72-generator construction using exact basis identities.

For clarity, one of the three-way interactions that looks superficially like our earlier Parker loop is *not* the same product: the Griess algebra is commutative and nonassociative, while the Parker loop has noncommutative as well as nonassociative signs. Neither product can be identified with the native TriOctagon recurrence by a shared cyclic notation.

## 4. Coupling the 300 component to the entire other two components

For any norm-squared-four short line representative \(\lambda\), the Griess trilinear form gives

\[
A*X_\lambda=(\lambda^T A\lambda)X_\lambda,
\qquad
\operatorname{proj}_U(X_\lambda^2)=\lambda\lambda^T.\tag{5}
\]

Distinct basis lines have no symmetric-component pairing. This is a useful concrete connection: the operation of a matrix on a short line is evaluation of its quadratic form on that line. Equivalently, short-line squares are the rank-one tensors that read it out. This includes the 552 lines already used above. The 98,280-line shell is reconstructed in the exact checkpoint-03 code branch (not a new unrelated coordinate code) as 552 two-coordinate, 48,576 octad-supported and 49,152 odd-coordinate lines. For the 300-dimensional sector the first 552 alone already span it through their squares, since the sums and differences of their outer products recover \(D_i+D_j\) and \(A_{ij}\).

### 4.1 The exact readout frame

Let \(P_\lambda=\lambda\lambda^T\) and sum over one representative of each antipodal short-vector pair. All degree-two and degree-four moments are independent of representative signs. We verify the even moments by direct integer enumeration in \(x=\sqrt8\lambda\) coordinates. Sign changes on any Golay word preserve the lattice: in its integer congruences the common parity remains fixed, the mod-four code support either stays fixed (even coordinates) or changes by that codeword (odd coordinates), and the sum condition is preserved by double evenness and self-orthogonality. Norm and antipodal classes are preserved too. For any monomial of even total degree at most four with a nonempty set of odd exponents, that set has size two or four. It has nonzero Golay syndrome by minimum distance and self-duality, so some Golay sign change negates the monomial. Its sum vanishes.

The direct computation gives, for any \(i\ne j\),

\[
\sum x_i^2=131040,\quad\sum x_i^4=483840,\quad\sum x_i^2x_j^2=161280.
\]

With the scaling of \(\lambda\) this yields the full matrix frame identity

\[
\boxed{\mathcal F(A)=\sum_\lambda\operatorname{tr}(AP_\lambda)P_\lambda
=2520\bigl(\operatorname{tr}(A)I+2A\bigr).}\tag{6}
\]

The operator has eigenvalue 65,520 on the scalar direction and 5,040 on the traceless 299-dimensional space. An explicit inverse is obtained by separating those two pieces. Also \(\sum P_\lambda=16380 I\), so the trace of \(A\) can be read from the sum of its 98,280 interaction coefficients. These are classical spherical-design properties of the Leech shell in this normalization; the value of the calculation is to verify them on our registered carrier and to show why the full family of readouts faithfully recovers the 300 coordinates. The script verifies all even moments, the code syndrome conditions used in the analytic proof, and evaluates (6) independently on a dense integer symmetric matrix. No approximation or least-squares fit is used.

### 4.2 The remaining component

Let \(S\) be the source's 4096-dimensional real representation, so \(W=S\otimes H\). For \(q,q'\in S\) and \(u,v\in H\), the source trilinear form (10.1.6) gives

\[
\begin{aligned}
A*(q\otimes u)&=q\otimes\left(A+\tfrac18\operatorname{tr}(A)I\right)u,\\
\operatorname{proj}_U((q\otimes u)*(q'\otimes v))
&=(q\cdot q')\left(\frac{u\cdot v}{8}I+\frac{uv^T+vu^T}{2}\right).
\end{aligned}\tag{7}
\]

The trace correction is essential for the unit \(I/4\). There is also a short conditional explanation of its coefficients. Suppose the action on the vector factor is isotropic with a uniform ansatz \(aA+b\operatorname{tr}(A)I\) and acts identically on each spin label. The actual triality fixes \(D_i\) and sends the odd-coordinate short representative with raw coordinates \(-3\) at position \(j\) and \(+1\) elsewhere to a tensor whose vector factor is \(e_j\), up to a sign. Its quadratic readout on \(D_i\) is \((1+8\delta_{ij})/8\), forcing \(b=1/8\) and \(a=1\). Thus the relative coefficients can be recovered from that source triality and the two distinct short-vector coordinate magnitudes, under the ansatz. We have not proved that the ansatz is forced by the native geometry, and the source's full action is not asserted to possess a continuous \(O(24)\) symmetry on every sector. The script checks all 576 diagonal coefficient witnesses and exact pairing of (7) on coordinate pairs with three matrix witnesses.

The remaining products need more than these formulas. In particular the full \(V*V\) signs, \(V*W\), and the \(V\)-component of \(W*W\) use the extraspecial group action and are not implemented in this checkpoint. This is not the full Griess algebra computation.

## 5. A genuine order-three action on all octad blocks

Checkpoint 03 recovered an order-three geometric permutation in the Parker loop. Here we investigate a different, published order-three transformation, the Monster triality of Seysen (8.1.4). On each of the 759 code octads \(d\), the octad-supported short lines have a 64-dimensional space with labels in the even subsets of \(d\), modulo taking their complements within \(d\). The new script checks that the restriction of our code to every octad is exactly the even-weight subspace on its eight positions.

Let \(K\) be that six-dimensional binary quotient. Put

\[
b(s,t)=|s\cap t|\pmod2,\quad q(s)=|s|/2\pmod2.
\]

Both are well defined on complement classes; \(b\) is nondegenerate on the quotient, and \(q(s+t)=q(s)+q(t)+b(s,t)\). Define the exact signed Fourier matrix \(F\) and diagonal phase \(S\) by

\[
F_{st}=\frac{(-1)^{b(s,t)}}{8},\qquad S_{ss}=(-1)^{q(s)}.
\]

These are the source's two involutions in the octad sector. In column-vector convention the source triality is \(T=SF\). This uses a binary overlap phase and a transform over all labels, not an ordinary physical rotation. The normalization follows from the 64 characters. Its order is derived without a fitted rotation. In the complement quotient the weight classes of representatives give 1 of weight 0, 28 of weight 2, and 35 of weight 4, hence

\[
\sum_{s\in K}(-1)^{q(s)}=1-28+35=8.
\]

Nondegeneracy gives \(F^2=I\). Completing the square in the character sum gives

\[
(FSF)_{xy}=\frac1{64}\sum_{z\in K}(-1)^{q(z)+b(z,x+y)}
=\frac{(-1)^{q(x+y)}}8=(SFS)_{xy}.
\]

Therefore \((SF)^3=I\). The script independently multiplies the integer matrices and verifies the cube before scaling. Its trace is 1 since \(b(s,s)=0\), so the multiplicities of \(1,\omega,\omega^2\), with \(\omega^3=1\) and \(\omega\ne1\), are 22, 21, 21. This is the same block for all octads after choosing a local coordinate order. It is a reconstruction and explanation of the classical finite Fourier operator, not a new Monster generator discovered from scratch.

### 5.1 One full-representation check obtained from the published sector actions

The published triality decomposition consists of the 24 fixed diagonals, 276 three-cycles of pair types, 759 octad blocks of dimension 64, and three cyclically permuted spaces of dimension 49,152 (one from the odd-coordinate lines, two from the tensor sector). Combining the calculated octad spectrum with those source cycle actions gives

\[
196884=24+3(276)+759(64)+3(49152).
\]

Only the fixed diagonals and the trace-one octad blocks contribute to the trace:

\[
\operatorname{tr}_{196884}(\tau)=24+759=783,
\qquad \operatorname{tr}_{196883}(\tau)=782.
\]

The eigenspace dimensions on the unital space are \(66150,65367,65367\). The published character table (Moonshine Beyond the Monster, Table 7.2) gives 782 on class 3A in the 196883-dimensional irreducible representation. Thus this is a consistency check against an independent classical group invariant, and it identifies the *source* triality's class. We did not generate or verify a full 196884-by-196884 matrix or its invariance on all products; the full trace is calculated from the known action on the unimplemented three-sector cycle and the implemented octad block. The geometric cube permutation remains a distinct operation.

## 6. An unbounded geometry, with no enclosing circle or square

The user's latest clarification is a separate design lead. A reflected spherical cap is precisely a lens whenever the reflected centre and original centre lie on opposite sides of the cutting plane. We record the following candidate, rather than declaring an exact reconstruction of the six-sphere arrangement. Let two equal balls of radius \(R\) have centres separated by \(d\), \(0<d<2R\). Cut one ball at the midplane and retain the cap on the other centre's side. Reflect it across that plane. The joined caps form exactly the intersection of the two balls, with

\[
h=R-d/2,\quad a=\sqrt{R^2-d^2/4},\quad V_{\rm lens}=2\pi h^2(R-h/3).
\]

Here \(h\) is the height of one cap, \(a\) is the radius of the join circle. The volume follows by integrating the circular cross-sections of each cap. For the usual equal-radius vesica separation \(d=R\), the three-dimensional lens has volume \(5\pi R^3/12\). Its planar meridian is the ordinary vesica. Other ratios give other lenses.

To construct a web without clipping to a finite square, place centres at every point of \(d\mathbb Z^m\), for \(m=2\) (disks) or \(m=3\) (balls), and choose

\[
\boxed{d/2<R<d/\sqrt2.}\tag{8}
\]

Each centre has exactly four overlapping nearest neighbours in 2D or six in 3D. Their overlap lenses are nondegenerate. Face-diagonal neighbours have separation \(\sqrt2d>2R\), so they do not meet; there are no triple overlaps because the nearest-neighbour lattice graph has no triangles. The union of all disks/balls is therefore connected and unbounded. Neither the edges of a square cell nor the faces of a cubic cell cut off the shape. The construction has translation symmetry but no outside circular boundary. At the witness \(d=1,R=2/3\), the cap height is \(1/6\), the join-circle squared radius is \(7/36\), and lens volume is \(11\pi/324\). This radius gives a repeatable mirrored-lens web, but not the strict \(d=R\) vesica ratio; that ratio adds further overlaps. Equation (8) is an explicit modelling selection, not recovered from the sketch.

There is a second, important distinction if the intended orange web is the *unoccupied space*. In 2D the disk overlaps cover the boundaries of each square lattice cell for \(R>d/2\), so the intervening four-arc voids are separated from one another. In 3D the voids can be connected through face-centre apertures. The distance from each face centre to the nearest lattice site is \(d/\sqrt2\), strictly greater than \(R\) under (8). A path along cell-centre to face-centre to cell-centre is outside every ball. Every point outside the balls inside a cube can reach its centre by a straight segment: each coordinate's distance to its nearest endpoint of the cell interval increases monotonically along this segment, so the squared distance to the nearest lattice site cannot decrease. Thus the entire open complement in 3D is connected and unbounded, as is the ball union itself. At \(R=d/\sqrt2\) the apertures close; there are still 3D cavities but not an open connected void. In 2D at that radius the entire plane is covered. A completely filled 3D cubic covering requires \(R\ge\sqrt3d/2\) and therefore cannot simultaneously retain only the strictly axial overlap joints. These are exact geometric trade-offs, not evidence of a physical network in the universe.

We have not inferred the precise packing, cut location, or ratios for the user's six spheres in a single box. The lattice construction is one exact candidate satisfying unboundedness and mirrored joints, with a connected free-space network specifically in 3D. It is also separate from the closed spherical 24-label model: there is presently no algebra-preserving map from this infinite network to the Leech lattice or to the full Monster. The truncated-cube graph result provides a more precise possible future interface: directed local adjacency can generate nonlocal symmetric interactions, even on a much larger graph. The additional finite closure and coding constraints must be explained rather than assumed when passing to the exceptional group.

## 7. Verification record and next step

The new exact experiment completed successfully with assertions enabled. Major counts:

| Check | Executed count |
|---|---:|
| Literal matrix-unit checks for the 300 basis | 90,000 |
| Old-to-new coordinate product comparison in the 852 basis | 725,904 |
| Triality product preservation in the 852 basis | 725,904 |
| Generated diagonal basis elements | 24 |
| Generated pair basis elements in three channels | 828 |
| Spanning-tree path controls | 276 |
| Short-line norm and lattice congruence checks | 98,280 |
| Fourth-moment entries | 576 |
| Tensor-to-symmetric pairing checks | 1,728 |
| Octad restriction checks | 759 |

The sparse product equivalence and triality checks cover all ordered basis pairs of their declared sectors; the trilinear Frobenius check examines all nonzero terms. Integer computations cover the common octad transform once, together with all local subset identifications; the order and trace proof then covers every identical block. These are execution counts, not independent theorem counts. The algebraic formulas, graph proof and moment cancellation supply the universal identities. No external Monster software oracle or independent reviewer was run.

**Where to go next:** Build the extraspecial group and its 4096-dimensional signed translation/character action explicitly in the same geometric code coordinates, then recover the missing short-line and tensor couplings. Verify the full five trilinear types and the published triality and centralizer actions in a common convention. Only then compare their constraints to the native TriOctagon operators. A successful reconstruction of existing mathematics is not enough to answer why the Monster exists; the remaining explanatory question is what selects these particular discrete restrictions and transformations over other allowed geometries and products. The negative controls above are important for avoiding numerical or geometric over-identification.

### Sources and reproduction

- M. Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5 (2025), especially §§5.3, 6.1–6.2, 8.1, 10.1 and 10.5; printed pp. 14–15, 20, 33–34, 41. https://arxiv.org/abs/2002.10921 . The relevant formula pages were visually checked. This is the authoritative normalization and sign convention for this note.
- M. Seysen, *A fast implementation of the Monster group: The Monster has been tamed*, Journal of Computational Algebra 9 (2024), 100012. https://doi.org/10.1016/j.jaca.2024.100012 . Background for the representation and triality.
- T. Gannon, *Moonshine Beyond the Monster*, ch. 7, Table 7.2. https://doi.org/10.1017/9781009401548.008 . Independent published character-table check.
- J. J. O'Connor and E. F. Robertson, *Archimedean solids*, MacTutor: https://mathshistory.st-andrews.ac.uk/Extras/Archimedean_solids/ . Classical polyhedron census.
- Checkpoints 01–03, retained in the archive, provide the cube, sphere, code and Parker loop constructions, and the exact source links to TriOctagon Paper B, Paper C and the Mathematical Atlas. These are not altered by this work. The older sphere carrier's restriction is retained; no unique physical or native dynamic attachment is established.

Reproduce this checkpoint in the archive directory with Python 3.10+ and NumPy:

```sh
python monster_griess_experiment.py > monster_griess_results.json
```

The script reads the checkpoint-01 serialized branch definition, checks the code it reconstructs against the earlier properties, and produces the actual JSON evidence. Earlier independent experiments may be rerun separately. No need for a full dense 196884-dimensional array.
