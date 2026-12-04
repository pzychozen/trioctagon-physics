# Monster research — checkpoint 08
## Hexacode transport, inverse boundary reconstruction, and descent of multiplication

3 December 2026 · continuation of checkpoint 07 · exploratory, exact mathematics

**Main result.** In the fixed-label, normal-channel cubical attachment of checkpoint 07, the complete space of permitted boundary words determines every interior handedness assignment on **every finite open rectangular array**, not just the eight-cell example. A constructive inversion uses one two-bit affine-slope probe per incoming face port on a selected side, and reads slopes on an adjacent side. The central structural discovery is that the local transfer on these slopes is exactly a pair of inverse, order-three, Hermitian-unitary maps on three coordinates over F4. Their graphs are classical hexacodes. In common port frames the two maps use the same balanced/transverse projector as our binary reduction of the native triad coupling. In addition, the cubic phase, commutator and associator forms from the local Parker loops descend through the zero-boundary modes to a well-defined boundary Moufang-loop product. These are conditional theorems about the retained code attachment, not a derivation of the Monster from continuous geometry or a physical communication law.

## 1. Source and scope

The input is the **star/path** registration of checkpoint 06 and the **normal-channel** interface of checkpoint 07, not the earlier affine-moving registration used for the explicit Griess algebra in checkpoints 04–05. The two local codes are retained exactly:

    G_h = {(a+c,b+c,a+b+c): a,b ∈ C, c ∈ D_h}, h ∈ {+1,−1}.

C is the span of all eight closed cube vertex neighbourhoods; D_h is the span of the twelve shortest antipodal paths of sign h. Binary vertex labels are 0 through 7, with bits specifying the three spatial axes. Code coordinates are 8i+v, where i is the channel. These are label coordinates, not 24 independent spatial axes. Both codes are the extended binary Golay code under different labellings; their intersection has dimension 10. The codeword SHA-256 values from checkpoint 07 are independently recovered from the geometry. No changes are made to the local word spaces, their handedness convention, or the matching rule.

For a box of side counts (a,b,c), let N=abc, S=ab+bc+ca. The local word at cell n has sign h(n) in its own 0/1 vertex frame. Checkpoint 07 also used the absolute-parity sign τ(n)=(-1)^(n_x+n_y+n_z)h(n); that distinction is preserved in the hash comparisons. A face perpendicular to axis i carries the four bits of channel i at that face's vertices. Adjacent ports match bit-for-bit at corresponding physical vertices; tangential channels are not identified. Exterior ports remain distinct even when they meet at a physical vertex. The previous theorems give a global matched space X_h and its labelled boundary image B_h, with

    dim X_h = 4S + K,     dim B_h = 4S,     K=(a−1)(b−1)(c−1).

The zero-boundary kernel has a basis of K elementary 2×2×2 block configurations. Each such block has the four bits of every one of its twelve internal ports equal to one (counting each interface once), all other ports zero. Those states are allowed in either local sign. These earlier results are used explicitly; the present executable also constructs X_h by a different forward sweep and verifies all 256 complete boundary-code hashes from checkpoint 07.

**Decisions:** positive coordinate directions specify an algebraic elimination order. The geometry, interface labels, boundary access and controlled choices of incoming data are fixed. Neither this sweep nor its inverse is a new native time-evolution equation. The construction concerns arbitrarily large finite boxes; it is not an inference of an entire infinite lattice's sign field from a boundary at infinity.

## 2. The exact local response

### 2.1 Four bits on a face have a useful decomposition

Order the four face vertices by their two remaining coordinate bits u,v, with the lower-numbered axis varying first. A port word f is the Boolean function

    f(u,v) = d + r u + s v + p uv.

All coefficients are binary. If its four values are f00,f10,f01,f11, then

    d=f00,
    r=f00+f10, s=f00+f01,
    p=f00+f10+f01+f11.

Thus p is the parity of the port. When p=0 the face is affine, with two slope bits (r,s) and one constant d. Complementing all four face bits changes only d. This is a quotient, not a claim that constants are physically irrelevant.

Call the three lower faces incoming and the three upper faces outgoing. The incoming domain consists of exactly the even-parity 12-bit triples of faces. Indeed their combined support is a corner dodecad in the self-dual local code; orthogonality imposes even parity, and checkpoint 07's corner projection has rank 11, so there are no further incoming restrictions. Each allowed incoming word has precisely two local completions, differing by the mask of the three outgoing ports. Consequently the outgoing slopes and parities do not depend on this ambiguity. Every channel is an even binary word (since C and D_h are even), so the parity of its two opposite ports is equal. This proves parity conservation along each axis in the matching model.

The previous constant-face characterization says all three incoming constants can be chosen freely for given incoming slopes in the zero-parity sector. Their changes have completions constant on every port. Therefore the outgoing slopes are independent of incoming constants too. In particular, all six affine input slopes may be independently specified, and they uniquely specify the six output slopes.

### 2.2 Derivation of the two transfer matrices

Encode the two slopes as r+2s, an integer in 0..3, with addition XOR. Pack three ports in a six-bit mask in axis order. Enumerate every a,b∈C and c∈D_h in the retained local formula, and compute both sets of face coefficients. The complete input/output slope relation is a graph on all 64 affine inputs. Its six binary columns (in bit order) are

    T_+ : (42,55,47,22,37,62),
    T_- : (31,41,26,61,59,21).

Equivalently each table entry below gives the two columns of the corresponding 2×2 block as two-bit masks. Rows are output axes, columns input axes.

    T_+ = [ (2,3)  (3,2)  (1,2) ]
          [ (2,1)  (3,1)  (1,3) ]
          [ (2,3)  (2,1)  (2,3) ]

    T_- = [ (3,1)  (2,1)  (3,1) ]
          [ (3,2)  (2,3)  (2,1) ]
          [ (1,2)  (1,3)  (3,1) ].

These are computed finite identities on the specified geometry, not fitted numerical matrices. The executable enumerates all 8,192 local words, checks the incoming fibres and parity, verifies the maps against all 64 inputs, and checks every block's rank. Every one of the eighteen blocks is invertible. Every one of the nine corresponding block differences is invertible as well. The whole matrix difference has binary rank 2. Both maps preserve the alternating form on the six slopes, which is the sum of r_i s'_i+s_i r'_i over ports. Alternatively this follows from self-orthogonality of the original code, because the dot product of two affine 4-bit words is exactly that alternating form. Both whole maps are invertible.

## 3. A surprising simplification: the local hexacode

The image of T_+−I is the two-dimensional plane with masks {0,30,43,53}. Its projections onto each port are invertible. Choose columns E=(30,43) and the induced local port frames E_0=(2,3), E_1=(3,2), E_2=(1,2). In each port, replace the old slope coordinate by its coordinates in E_i. These frames are used on both sides of every cell, so adjacent normalized port words still match without any sign-dependent relabelling.

In the new two-bit coordinates identify (1,0) with 1 and (0,1) with ω, where ω²+ω+1=0 in F4. Then the normalized maps become

                  [ ω    ω²   ω² ]
    T̃_+ =         [ ω²   ω    ω² ]
                  [ ω²   ω²   ω  ],       T̃_- = conjugate(T̃_+).

All 128 combinations of input and sign are checked against the original binary matrices. There is no adoption of a new local transfer in place of the observed one.

Let J be the 3×3 all-one matrix, P=I+J. In characteristic two J²=J, P²=P, PJ=0, and I=P+J. **P is exactly L3 mod 2**, the reduction of our existing integer triad coupling, now extended to F4. We have obtained

    T̃_h = P + ω_h J,    ω_+=ω, ω_-=ω².                 (1)

P projects onto the sum-zero plane; J onto the balanced line. This gives a simple exact interpretation: the transverse plane is fixed and the collective balanced component undergoes one of the two inverse three-cycles. Thus T̃_+³=I, T̃_-=T̃_+⁻¹, and their common fixed space has dimension four over F2. This is a local **finite-field transfer**; it is not the native real/complex recurrence, its 120° spatial rotation, the earlier full-interface holonomy, or either Monster conjugacy class 3A/3C.

With conjugation x→x² on F4, the Hermitian form is <x,y>=sum_i x_i conjugate(y_i). P and J are orthogonal self-adjoint projectors. Both ω and ω² have norm 1. Equation (1) therefore proves unitarity. It also gives a conditional selection theorem in the reverse direction: any F4-linear unitary map fixing the transverse plane pointwise must preserve its one-dimensional orthogonal complement and act there by a norm-one scalar. The three possibilities are 1,ω,ω². Requiring a nonidentity balanced action leaves exactly the two maps in (1). No arbitrary diagonal or coupling coefficient is then needed. Fixing the transverse plane, working over F4, and imposing unitarity are the stated conditions; they have not been deduced from continuous geometry without the retained code.

The six-symbol graph of T̃_h, consisting of (x,T̃_h x), is a dimension-three F4-linear, Hermitian-self-dual code. Its weight distribution, from all 64 words, is

    1 + 45 z⁴ + 18 z⁶.

It is the classical [6,3,4] **hexacode**. An explicit equivalence avoids relying on a weight match: for T̃_+, scale columns by (ω²,ω,ω) and rows by (1,ω²,ω²), with inverse rescalings understood on the graph's input/output coordinates as appropriate. Its matrix becomes

    [1   1   1 ]
    [1   ω   ω²]
    [1   ω²  ω ],

which is the usual systematic hexacode generator block. The negative sign gives its conjugate. The six actual ports of our cell are not asserted to be the six tetrads of the classical Miracle Octad Generator (MOG). In particular two constant face masks on different axes need not sum to a Golay codeword; the port partition does not satisfy the usual sextet condition. The result is the explicit *affine slope quotient* and its equivalence to the hexacode, not a new construction of that already classical code.

The hexacode is a well-known part of classical Golay and Monster constructions. This gives a closer algebraic link between the triad operator and the exceptional-group research, rather than merely another agreement of dimensions.

## 4. Forward transfer across an arbitrary rectangular array

Given any assignment h(n), prescribe an affine word on every incoming exterior port. At each cell in increasing coordinate order, all three incoming ports are known from predecessors or from the exterior. Their parities are zero, so a valid completion exists. The two possible completions have the same outgoing slopes. Those outputs are passed to the next cells along the positive axes. This constructs an actual global matched word, with no restriction on the original incoming slopes. The full word may depend on the arbitrary constant choices; the outgoing slope data do not.

Consequently the boundary code induces a well-defined response map A_h on the 2S binary input slopes. It is F4-linear in the common frames (1). Summing the local Hermitian inner-product equalities over cells cancels all internal ports in pairs, yielding

    <A_h x,A_h y> = <x,y>.

The input and output spaces have equal F4-dimension S, so A_h is unitary. In particular, its graph is a Hermitian-self-dual [2S,S] code over F4, for every size and sign field. It is not in general another hexacode of length six. Exact tests form seven complete response matrices up to the 8³ box (384 symbols in the graph), compare all pairs of columns, and check multiplication by both nontrivial field scalars on every input coordinate.

**Minimum-distance lower bound.** A Hermitian-self-dual F4 code has even weights. A graph word of weight two would have precisely one nonzero incoming and one nonzero outgoing symbol, since A_h is invertible. From one nonzero incoming port on axis i, however, there are three distinct exterior outputs whose unique directed paths are respectively: straight along i, turn immediately and go straight along j, and turn immediately and go straight along k (the other two axes). Each path uses only nonzero scalar blocks from (1). All three outputs are nonzero, a contradiction. Thus this whole graph family has minimum distance at least four. The exact minimum at larger sizes remains open. For one cell the weight enumerator is the hexacode's; for the tested two-cell example it is 1+30 z⁴+300 z⁶+585 z⁸+108 z¹⁰. The latter enumeration uses all 4⁵=1024 words. These calculations do not say the full *binary* boundary code is a Golay code at larger sizes.

## 5. Main theorem: reconstruct every interior sign

**Theorem (labelled inverse boundary problem).** For each fixed finite open rectangular array of positive side counts a,b,c, the map h↦B_h is injective. More strongly, use only the affine-slope part of its boundary response. One nonzero input probe on each of the bc low-x face ports, observed on the high-y face ports in the same z-slice, suffices to recover all abc signs. Any two distinct input/output axes can be used instead. A probe prescribes all incoming slopes to be zero except for one chosen nonzero two-bit slope at a single incoming port, with incoming parities all zero. Its outgoing slopes are unique across all completions. This is a statement about boundary data of an exact static linear relation, not about physically exciting a cell or measuring it in time.

**Proof.** Denote the probe at low-x position (0,y,z) by e(y,z). To determine the sign at (x,y,z), inspect the response of this probe at the high-y port of (x,b−1,z). The relevant directed paths cannot increase z and return to the original z, cannot increase x past x and return, and cannot start below y. Thus all their cells lie in the rectangle

    [0,x] × [y,b−1] × {z}.

Decode each z-slice in order of increasing x and, at each x, decreasing y. All cells in that rectangle except the target have already been determined. Evaluate the two possible predictions for its sign using that rectangle only.

Every path not through the target is unchanged. There is exactly one directed path from the probe to the observed output that goes through the target: travel in x along row y, then in y along column x. Its prefix and suffix transfer factors are invertible, as is the difference between the two local x→y blocks. The difference between the two predictions is therefore the product of these invertible factors and the nonzero input slope. It is nonzero. Exactly one of the two signs yields the observed two-bit output. Induction recovers all signs. The existence and uniqueness of outgoing slope data for the probes were proved in §4. If B_h=B_g, their compatible slope outputs must agree for every probe, so the reconstruction yields h=g. QED.

This proof allows defects at arbitrary depths, multiple simultaneous sign changes, thin boxes, and arbitrary nonlayered sign fields. No assumption of a single defect, random signs, or minimal energy enters. The decoder reads only the probe responses and already decoded signs. It does not read the hidden assignment, search all possible signs, or use the full boundary-code hash to guess the answer. Its present rectangle implementation is deliberately simple; it uses O(a²b²c) cell-transfer work for x→y inversion. It can store the bc probe outputs or just the relevant abc two-bit readings. We make no claim that this number of probes is minimal.

**Scope of identifiability.** This is fixed-label identifiability from controlled boundary behaviour. Different signs can share individual admissible boundary words, including zero. One arbitrary boundary snapshot is insufficient. If relabellings of the geometry or independent port frames are unknown, the inverse problem changes. A completely absent boundary on an infinite network is also not covered. The interior *state* is still nonunique: the K compact modes of checkpoint 07 remain in the projection kernel for a fixed sign assignment. The theorem identifies the internal rules, not every internal configuration.

### 5.1 Executed verification and multiple-flip distance

All 256 sign assignments in 2×2×2 are decoded exactly. Independently, the complete boundary bases are obtained by full 4-bit port sweeps using legal incoming words plus all free constant completions; every canonical hash matches checkpoint 07's elimination-based result. The 256 probe signatures are distinct. All 32,640 unordered pairs of assignments have their true boundary-code intersection codimension computed by binary elimination. The results are:

| Number of sign changes | Intersection codimension | Number of unordered pairs |
|---:|---:|---:|
| 1 | 2 | 1,024 |
| 2 | 4 | 3,584 |
| 3 | 6 | 7,168 |
| 4 | 8 | 8,960 |
| 5 | 10 | 7,168 |
| 6 | 12 | 3,584 |
| 7 | 14 | 1,024 |
| 8 | 12 | 64 |
| 8 | 14 | 64 |

A useful negative result: although no two assignments collapse to the same boundary code, a large number of changes need not give twice that number of independent boundary constraints. The last two rows are a concrete counterexample to extrapolating the single-cell codimension formula. These are exact finite distance results; a general formula for multi-cell intersection codimension is not claimed.

| Cubic array | Hidden signs | Required probes for x→y | Recovered in test |
|---:|---:|---:|---:|
| 2³ | 8 | 4 | all 256 assignments |
| 3³ | 27 | 9 | all tested |
| 4³ | 64 | 16 | all tested |
| 6³ | 216 | 36 | all tested |
| 8³ | 512 | 64 | all tested |
| 12³ | 1,728 | 144 | all 1,728 signs of a seeded random assignment |

The code also checks rectangular 1×5×3 and 2×3×4 arrays and all six ordered axis pairs for smaller arrays. Across the larger/degenerate tests there are 95 decoding runs and 5,246 decoded cell signs, plus 2,048 sign decisions in the exhaustive eight-cell runs. 802 probe comparisons against full four-bit port-word sweeps with randomized constant choices agree exactly. The arbitrary-size result follows from the theorem, not from the largest finite test.

## 6. Reconnect to multiplication: the boundary inherits the local code-loop signs

The original research concerns the Parker loop as one algebraic component used in Monster constructions. Here we connect the local copies through the **same interface already adopted in checkpoint 07**. We do not glue entire Griess algebras or suppose a product on the unbounded network is the Monster group.

Treat a matched field x as the concatenation of its N local 24-bit words. As a subcode of the direct sum of N doubly even Golay codes, X_h is doubly even and self-orthogonal. The standard square, commutator and associator forms of a binary code loop are

    q_X(x)=|x|/4 mod 2,
    b_X(x,y)=|x∩y|/2 mod 2,
    a_X(x,y,z)=|x∩y∩z| mod 2.                         (2)

Here weights count local incidences; an internal bit is counted twice. These are the sum of the respective local code-loop forms. The local codes need not use the same factor-set gauge. The direct-sum code loop amounts to multiplying the local central signs into one sign, which is an explicit choice of central product, not a recovered native dynamical rule. Existence and the relation to symplectic cubic spaces are classical (Griess/Hsu). The triple form is the polarization of the quadratic-polar form, as at checkpoint 03.

**Theorem (descent).** All three forms (2) descend to the labelled boundary space B_h independently of the choice of internal lift. Therefore the matched code-loop product admits a central quotient with a single retained ± sign and boundary coordinates of dimension 4S.

**Proof.** We first establish the required parity constraint. In any field, the port parity p_i is preserved across opposite faces of each cell; matching makes it constant along the corresponding axis ray. The incoming constraint from §2 gives, at every cell,

    p_x(y,z)+p_y(x,z)+p_z(x,y)=0.                      (3)

Taking the double finite difference in y,z shows the sum of p_x at the corners of every rectangle is zero, with analogous identities for the other axes. Equivalently all such fields have

    p_x(y,z)=u_y(y)+u_z(z),
    p_y(x,z)=u_x(x)+u_z(z),
    p_z(x,y)=u_x(x)+u_y(y).

For example, fix z0, use u_x(x)=p_y(x,z0) and u_y(y)=p_x(y,z0), and recover u_z by the rectangle identity for p_y; equation (3) then supplies the remaining identities. Adding a common constant to all three potentials changes no p. Every potential choice is realizable: give the incoming ports these parities and arbitrary slopes/constants, and extend cell by cell using the incoming-domain lemma. Hence the parity field has dimension a+b+c−1.

Let k be a compact basis mode of checkpoint 07, on an elementary 2×2×2 block. The local weights total 8×12=96, so q_X(k)=24=0 mod 2. For any x, the commutator form with k is the sum of the parities on the twelve internal faces of the block: each face is counted twice before division by two. For each of the three axis families the four parities form a rectangle, so the sum vanishes by (3). Thus b_X(k,x)=0 for every x. Finally, for any x,y, each occupied internal bit of k contributes twice to the triple intersection, while its exterior is zero. Therefore a_X(k,x,y)=0. These statements imply q_X(x+k)=q_X(x) by polarization, and thus q_X is constant on cosets of the entire zero-boundary kernel, which is spanned by these block modes. Its polarizations descend as well. In fact the triple form on the quotient is exactly

    a_B(u,v,w) = |u∩v∩w| mod 2                       (4)

on exterior words, because every interior contribution cancels pairwise.

In the loop of X_h, the preimage of the compact kernel is central and has exponent two: its lifts commute and associate with all lifts by (2), and their square sign is zero. Choose a basis of the compact kernel and extend it to a basis of X_h. A compatible normalized factor set can be chosen to depend only on the quotient coordinates, since the cubic q is constant on the kernel cosets. Equivalently take a central subgroup lifting the compact kernel disjoint from the central sign. Quotienting by it gives the loop with underlying set F2×B_h and q_B, b_B, a_B. The complement/sign gauge is a choice; the cubic space and loop up to equivalence do not depend on it. Existence can also be seen directly from the standard polynomial factor-set construction (below). QED.

Thus the finite local loop multiplication is not lost at the boundary when localized degrees are removed. At the same time, this does not establish a Griess product on arbitrary networks, a Monster group action on the resulting boundary loop, or an isomorphism to the Parker loop except at the single-cell scale.

### 6.1 Explicit factor set and executable check

Take any boundary basis b_i and consistent lifts X_i. Let q_i=q_X(X_i), b_ij=b_X(X_i,X_j), a_ijk=a_X(X_i,X_j,X_k). These are lift-independent. For boundary coefficient vectors x,y define

    θ(x,y) = sum_i q_i x_i y_i
           + sum_{i<j} b_ij x_i y_j
           + sum_{i<j<k} a_ijk (x_i x_j y_k+x_i x_k y_j+x_j x_k y_i).

All arithmetic is binary. The normalized product is (x,s)(y,t)=(x+y,s+t+θ(x,y)). Its square, commutator and associator are the forms (2)–(4) by direct polarization. This factor formula is reused from checkpoint 03 and is the classical cubic-code-loop construction, not claimed novel here. It acts on 2^(4S+1) states; for a single cell this is 8192, for a 2³ array it is 2^49. Those are loop orders, not Monster group orders, and no enumeration of those huge loops is implied.

The implementation builds the polynomial for eight concrete assignments in four shapes through 2³ and checks 400 seeded triples per assignment (3,200 square, commutator, associator and Moufang comparisons in each category). It verifies compact kernel bases for 14 shape/sign combinations, and commutator orthogonality on all basis vectors for all 84 compact basis modes across the examples; small cases additionally check every basis pair for their associator. Explicit triples giving nonzero associator at dimensions 12,20,32,48 are saved. The general descent proof is independent of these finite checks.

### 6.2 A negative result: exterior weight is not the inherited phase

The full binary boundary code is always self-dual by checkpoint 07. When is it doubly even? Let I(x) count occupied bits on internal interfaces, counted once. Then

    |x|=|π(x)|+2 I(x).

Since |x| is divisible by four, the boundary is doubly even iff I(x) is even for every matched word. Modulo two the sum of internal bits is

    (a−1) Σ_y,z p_x(y,z) + (b−1) Σ_x,z p_y(x,z) + (c−1) Σ_x,y p_z(x,y).

Substituting the potentials from (3) reduces this to

    (b+c)Σ_x u_x(x) + (a+c)Σ_y u_y(y) + (a+b)Σ_z u_z(z).

All the potentials are available, modulo the common constant gauge (which does not affect this expression). It vanishes identically iff a,b,c have equal parity. Thus **B_h is Type II (doubly even self-dual) exactly when all three side counts have the same parity**. Otherwise it is singly even. This is independent of h. The criterion is checked on all 14 explicit basis constructions in §6.1.

Even if all side counts have the same parity, q_B need not equal |boundary word|/4. An all-plus 2³ example from the executed sweep has boundary word 0x3aa6c9 (length 96) of weight 12, consistent lifted word 0x352244563041 (length 192) of weight 16. The inherited square bit is 0, while the naive exterior square bit is 1. A 2×1×1 example has a boundary word of weight 14 and a lift of weight 16, so the naive quarter-weight expression is not even an integer. These hex masks use the exact port/cell ordering defined in the executable. The missing internal contribution cannot be discarded merely because the boundary code is self-dual. This is a statement about the labelled forms, not proof that the two abstract loops are nonisomorphic in every such case.

## 7. Which geometric symmetries survive the interfaces?

A simultaneous signed permutation of the three spatial axes and channel labels permutes the local vertices, ports, and cells consistently. Let g be its orthogonal signed permutation, with determinant ±1. The original star family is carried to itself and the path determinant signs transform by det(g). Thus g maps the full matched space with sign field h to that with field h' defined by

    h'(g n)=det(g) h(n).

This statement includes relabelling the box's side lengths under axis permutations. On a cubic box the entire group of 48 signed axis permutations acts on the family. Coordinate permutations preserve weights and all three forms (2); compact modes map to compact modes, so the action gives corresponding isomorphisms of the boundary cubic spaces and boundary loops (up to central-sign gauge). For a fixed labelled sign field, within this geometric group the surviving spatial boundary symmetries are exactly the stabilizer of that transformation rule, by injectivity in §5. This is a characterization **within the specified geometric group**, not a classification of all abstract boundary-code automorphisms.

The executable checks both local signs under all 48 signed permutations and full-field/boundary spanning-space covariance under all 48 transformations on a fixed seeded 2³ assignment. It also checks a negative control: rotating channels alone while keeping cells and face labels fixed is not a symmetry of the normal matching. For two adjacent plus cells, the valid local words 0x300ce4 and 0x6088d2 have common x-interface mask 12; after the channel cycle they become 0x0ce430 and 0x88d260 with shared-face masks 4 and 8, hence fail matching despite both rotated words remaining local Golay words. This separates native channel symmetry from simultaneous spatial/port covariance.

We have not supplied the outstanding coherent full cube-group lift in the Griess algebra or the full triality sign dictionary. The order-three transfer and code-loop descent are a narrower, directly checked reconnection to multiplication. Do not identify this transfer with classical Monster triality.

## 8. Verification, sources and next decision

The standard-library experiment reconstructs the two local Golay codes by exact bit operations, checks their SHA-256 values, derives the transfer from the local words, obtains a direct-sweep basis independently of checkpoint 07's global nullspace method, performs the boundary inversion using responses only, and tests the inherited phases. It prints deterministic JSON with the complete local matrices, explicit weights, witness masks, per-shape decoding cases, distances, and named check counts. The previous 28 archive entries are preserved byte-for-byte. A fresh extraction and rerun of this checkpoint reproduces its JSON. No test has been treated as a proof for untested sizes; the general conclusions rely on the arguments in §§4–7. No repository edits, commits, publications, external Griess-software tests or native recurrence runs are made.

**External context consulted:**

- Native triad integer coupling, pinned source already retained in checkpoint 06: https://github.com/pzychozen/trioctagon-physics/blob/73589d690cc87eec038fdb086d60e18280b5ec02/kernel_physics/dynamics.py#L1-L13 . The binary reduction was adopted in checkpoint 06, not derived from the complex dynamics.
- J. H. Conway / N. J. A. Sloane hexacode and Golay context, as summarized by the systematic construction and column rule at https://giam.southernct.edu/DecodingGolay/introduction.html and https://planetmath.org/hexacode . The hexacode identification above is explicit and independently enumerated; this is an established code, not a claim of priority.
- G. D. Forney Jr., *Codes on Graphs: Fundamentals*, arXiv:1306.6264, https://arxiv.org/abs/1306.6264 . Forney and H. Gluesing-Luerssen, *Observability, Controllability and Local Reducibility of Linear Codes on Graphs*, https://arxiv.org/abs/1202.0534 . Their published abstracts supply the appropriate context of internal/external realizations; this note's proof of sign-field identifiability is separate from ordinary state observability.
- D. Jekel, *Layering ∂-Graphs and Networks*, arXiv:1601.00247, https://arxiv.org/abs/1601.00247 . The abstract describes layer-stripping inverse network problems. Our positive-axis rectangle argument applies to the specific binary/field transfer, not an electrical-network model imported from that paper.
- T. Hsu, *Moufang loops of class 2 and cubic forms*, Math. Proc. Camb. Phil. Soc. 128 (2000), 197–222, https://doi.org/10.1017/S0305004199003977 . E. A. O'Brien and P. Vojtěchovský, *Code loops in dimension at most 8*, J. Algebra 473 (2017), 607–626, https://doi.org/10.1016/j.jalgebra.2016.11.006 . The article abstracts establish the general cubic-form setting; the explicit factor set, previous checkpoint and direct calculations are used here. No inaccessible full-text proof is claimed to have been reviewed.

**Limitations.** No independent mathematical review or exhaustive literature-priority survey has been performed. The cubical registration, binary Golay constraints, normal-port rule and central sign composition are adopted. Equation (1) is a consequence of these choices and provides conditional uniqueness, not a derivation of the full Griess algebra or of the Monster's necessity. This work also does not identify the actual curved vesica/sphere packing with this abstract cell network, establish a physical field, instantaneous propagation, or an infinite boundary reconstruction. An exterior code's ability to identify a prescribed local law is distinct from reconstructing every state or explaining the origin of that law.

**Next concentration:** Return to the original Monster objective with a stricter selection question. Use the recovered balanced/transverse F4 structure and the phase forms to classify which automorphisms of the local hexacode lift to the *full* 24-bit Golay registration while respecting the six normal ports, then determine which of those lift to the extraspecial/Monster representation and are compatible across neighbouring cells. This will connect the new face-based registration to the earlier Griess multiplication by an actual intertwining map, instead of assuming that different threefold actions or different Golay labellings are identical. In particular, the distinction between classical triality and the finite-field transfer is to be retained. The inverse-boundary problem for the stated fixed-label boxes is closed by the theorem; there is no reason to spend the next checkpoint repeating larger inversions.

### Reproduction

Extract the archive into an empty folder. With Python 3.10+:

```
python monster_boundary_inverse_experiment.py > monster_boundary_inverse_results_rerun.json
```

Compare this output byte-for-byte with `monster_boundary_inverse_results.json`. The new program only requires the retained `monster_selection_results.json` and `monster_gluing_results.json`; it uses no external packages. See `SHA256SUMS_checkpoint_08.txt` for archive integrity.
