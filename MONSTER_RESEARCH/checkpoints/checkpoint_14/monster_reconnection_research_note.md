# Monster research — checkpoint 12
## Minimal geometric reconnection, nearest sextet lattice operators, and an exactly distinguishable/invisible split in the connected web

Continuation of CP11. Exploratory exact mathematics, 3–4 December 2026. No repository edits or native dynamics runs.

**Main results.** The four nearest genuine Golay sextets from CP11 are not unrelated optimal assignments: they are exactly the four choices of an unmarked cube body diagonal. Three disjoint antipodal exchanges, one per channel, turn the six square-face ports into six cube-neighbourhood tetrads. This yields a geometric transversal for the classical order-three nonmonomial Leech-lattice operation without a separate transversal search. The original fixed-port gluing does not itself perform this reconnection. A new, explicitly adopted reconnection interface admits all the local words, retains the exact CP08 even-slope transfer, but changes the interior freedoms from elementary eight-cell modes to ordinary square-cycle modes. The new diagonal choice supplies a two-bit source to the balanced slope sector. Its boundary inverse is not injective: a precise line-sum theorem identifies the invisible source dimension, and two distinct full boundary-code collisions are computed. The new rules are conditional; no claim of deriving the Monster's necessity, physical universe geometry or a native continuous reconnection law is made.

## 1. Retained carrier and code

Use the CP06–11 conventions throughout. Cube vertices are `v∈F2^3`, with labels 0 through 7 and coordinate flips `e_j=1<<j`. The 24 coordinates are `(j,v)` with integer label `8j+v`. They are not 24 physical spatial dimensions. Write `1=111` when used as a vertex displacement (integer 7), and write `all=255` for the eight-bit all-one word. To avoid confusion, a set of vertices is represented by its eight-bit incidence mask. `+` and XOR between masks mean symmetric difference.

The star at a vertex `u` is

    S(u)={u,u+e_0,u+e_1,u+e_2}.

`C` is the four-dimensional star code. `D_h` is the four-dimensional span of all shortest antipodal paths of handedness `h=±1`, in the CP06 sign convention. Reconstruct these from adjacency and permutation signs. Both previous Golay hashes are recovered exactly:

    G_h={(a+c,b+c,a+b+c): a,b∈C, c∈D_h}.

The codes are doubly-even, self-dual, and have minimum nonzero weight eight (retained CP06 proof). `C ∩ D_h={0,all}`. The executable regenerates the support codes and checks their CP06 word sets and the CP07 Golay hashes, rather than assuming a new labeling. The six old normal-channel ports are

    P_{j,b}={(j,v): v_j=b}, j=0,1,2; b=0,1.

Order them as the three `b=0` ports then the three `b=1` ports, masks `[85,13056,983040,170,52224,15728640]`. This is CP08/09/11 ordering. Only opposite-port unions are octads. A genuine sextet consists of six disjoint tetrads with all fifteen pair unions in the code. This is the classical Golay sextet property; the seven refinements of a trio are known combinatorial structures [1,2]. The geometric characterization and the network below are specific to the retained registration.

## 2. Derive the nearest four sextets without a million-assignment search

### 2.1 A three-exchange formula

Choose one of the four body diagonals `d={u,u+111}`, represented by `u=0,1,2,3`. In channel `j` exchange the two incidence labels at

    u+e_j  and  u+e_j+111.

Let `σ_d` be the product of these three disjoint transpositions. Each uses one of the *other* three body diagonals, once each. The permutation is independent of which endpoint represents d and is its own inverse. For each j the square face containing u loses its antipodal-to-neighbour corner and gains the neighbour on the opposite face; it becomes the star at u. The opposite square becomes the star at u+111. More explicitly, if `b=u_j`,

    σ_d(P_{j,b})={j}×S(u),
    σ_d(P_{j,1-b})={j}×S(u+111).

Hence the same star partition of the eight vertices appears in all three channels, with one swap per channel. This is an exact combinatorial reallocation of six coordinate labels, not six spatial translations of material. It can be interpreted passively (change membership, retain G) or actively (transport a word by σ, use σG on fixed physical slots); these interpretations must not be conflated.

| d (smaller vertex index) | Three pairs of 24-coordinate labels |
|---:|---|
| 0 | (1,6), (10,13), (19,20) |
| 1 | (0,7), (11,12), (18,21) |
| 2 | (3,4), (8,15), (17,22) |
| 3 | (2,5), (9,14), (16,23) |

Any two of the resulting six tetrads have union in both G signs. Within one channel the union is the all-one octad; across two channels the two nonzero blocks are equal or complementary C words, giving a word of G by the defining formula and `all∈D_h`. Every candidate exactly matches one of CP11's four optimal sextets. All proper cube rotations act transitively on these four choices, inducing all 24 permutations of the four diagonals. An unmarked isolated cube therefore supplies **no deterministic rotation-equivariant choice of one diagonal**: the image of a rotation-invariant input would have to be fixed by the transitive action. A marked state, boundary condition, or further selection law is required to pick one.

### 2.2 Why these are all the minimizers: a coset proof

Let `[P]` denote the coset of a tetrad modulo G. All six tetrads in a genuine sextet have the same coset s because their pairwise XORs are codewords. The original ports have three distinct cosets p_j (opposing pairs share their coset). The difference `p_i+p_j` for i≠j has minimum Hamming weight exactly four. This is a finite lemma in the retained registration: the exact executable checks all 4,096 words in each of the three cosets for both signs and obtains minimum four in every case. In particular we do not assume this property for an arbitrary Golay port partition.

If s equals one of the p_j, four original ports in the other two pairs differ from their matched tetrads by at least four coordinates each (at least two reassignments per port). The cost is at least eight. Otherwise all six matched ports differ from their tetrads, so at least one reassignment per port is needed: cost at least six.

The star candidates achieve six. If any sextet attains six, s differs from all three p_j and each symmetric difference with the matched old port is a duad. There is at most one weight-two representative of a coset, since two distinct such masks would differ by a nonzero word of weight ≤4, forbidden by Golay distance eight. Opposite old ports therefore use the same duad. It must exchange one coordinate from each of the two ports, because both resulting tetrads have size four. In particular every minimizer preserves the original three eight-coordinate axis blocks.

Now classify every axis-preserving sextet. Choose one tetrad `s_j` per axis and take its complement as the other. A pair union from two axes gives a Golay word with the third block zero. Such a word has both blocks in C (the defining G formula with the zero block forces the balanced c into C∩D_h), and their XOR lies in C∩D_h. Thus `s_i=s_j` or `s_i=s_j+all`, and all three axes use the same complementary pair of weight-four C words. There are seven such pairs: four star/antistar pairs, three diagonal-rectangle pairs. A star intersects any axis face in one or three points; a diagonal rectangle intersects any axis face in two. Their optimal matching scores are respectively 18 and 12. This proves that exactly the four star pairs minimize reassignment over *all* sextets and matchings, in both signs. The finite script also exhausts 35^3 axis-preserving partitions per sign, independently recovering just these seven.

## 3. A natural nonmonomial Leech operation on every nearest sextet

CP10–11 used genuine sextets at distance sixteen in the CP11 membership objective. Here no search for a separate transversal is needed. Let

    r_d = {(j,u),(j,u+111): j=0,1,2}.

It takes exactly one star centre from each tetrad of the new sextet. For a tetrad t from this sextet, `r_d+t` has balanced component (in the G formula) equal to a parity tetrahedron: replace the centre of a star by its antipodal vertex. That tetrahedral mask belongs to both D signs. Pairwise block differences are either zero or the star mask in C. Hence `r_d+t∈G_h` for every t and either sign. This supplies the MOG-style transversal condition geometrically. The classical MOG characterizes Golay words using column and distinguished-row parity together with the hexacode [3].

On each star tetrad use the classical block of Seysen's nonmonomial Leech-lattice operation [4], in CP10's column convention:

    O_d|_{S(u)} = D_u (2I_4-J_4)/2,

where D_u negates just the row indexed by u. Use the analogous block on S(u+111) and repeat the same eight-coordinate operator on each of the three channels. Let O8 be this eight-coordinate operator, so `O_d=I3⊗O8`. This is a known type of lattice isometry, now realized in the nearest frame of our retained geometry. `O_d^T O_d=I` and `O_d^3=I`; it is not the identity. The script checks integer numerators, not numerical tolerances. It also verifies on the CP09 exact raw Leech basis B that `B^-1 O_d B` is integral of determinant one, for all four d in the plus branch. Independently all 98,280 antipodal short-vector lines are regenerated for each sign and each O_d maps that exact set to itself (786,240 line-image comparisons). This directly checks the minus registration as well, without making up a different basis. No new Clifford/spin or Griess implementation was attempted in this checkpoint. CP10's classical lift theory is the available downstream framework, not a newly executed lift here.

The distinguished quotient class of raw `8e_0` in Λ/2Λ changes under all four O_d, checked in the retained integral basis. This is the nonmonomial lattice stage required to leave the distinguished-class stabilizer, rather than an ordinary coordinate rotation. The full Monster generation theorem still depends on CP10's imported classical construction. The expression

    O_d = σ_d H_{physical,d} σ_d

is exact as a linear map: the middle H acts independently on the six original physical ports, with the chosen centre row negated. This provides a reversible regroup–mix–regroup description of the *final* lattice isometry. It does **not** turn its individual factors into lattice symmetries: CP11's original-port obstruction still applies to H, and σ is not an automorphism of the original labelled code.

The operator commutes with `L3⊗I8`, the lifted channel coupling alone, because it is repeated identically in all three channels. It does not commute with the cube adjacency A: the commutator `[O8,A]` has rank four (exact rational rank), for every d. This is a concrete obstruction to identifying the whole operation as a symmetry of the complete preexisting spatial stencil. The integer operator `L3 mod2 ⊗(I+A)` cannot be equated with the real half-integral O_d by a naive mod-two reduction. No continuous nonlinear TriOctagon orbit is executed here.

## 4. Fixed interfaces cannot enact the reconnection automatically

The CP07 normal-channel identification equates four fixed physical slots across each shared face; its full-face transport and chirality changes act on states in a prescribed labeling. None changes which four coordinate labels belong to a port. A code automorphism acting on an old port partition cannot change the number of valid octad unions (three rather than fifteen), even if it does not itself preserve the partition. Thus neither a port-preserving operation nor a mere automorphic relabeling solves CP11's obstruction.

For an active three-swap permutation with r∈{0,1,2,3} of its disjoint exchanges applied, a word w of G can remain in G only if it is fixed by the permutation: otherwise the nonzero word `w+σw` has weight ≤6, contradicting minimum distance eight. Fixed words impose r independent equality conditions, since any nonempty sum of the corresponding disjoint duads has weight ≤6 and cannot be in G=G^⊥. Consequently

    dim(G ∩ σG)=12−r.

For the full switch only 512 of the 4,096 words belong to both labelled codes, even though the permutation is an invertible isometry from G to σG and preserves local weight/phase forms. All 64 combinations of two signs, four diagonals, and eight subsets of swaps are verified.

To separate isolated relabeling from physical interface changes, represent each cell using its original G coefficient variables and impose either its old fixed matching or the new matching through σ on its ports. For a two-cell interface each set of constraints has rank four, leaving dimension twenty. Exact rank comparisons of their combined rows give:

| Switch assignment | Old/new intersection dimension |
|---|---:|
| Neither switched | 20 |
| One endpoint switched | 19 |
| Both switched, changed slot aligned | 19 |
| Both switched, changed slots different | 18 |

All 300 cases (three axes, two independent signs, old or four choices on each endpoint) are checked. This is a restricted no-go for retaining all old states on unchanged labelled interfaces. A general transformation of the cell *states* with more freedom is not ruled out. The exact row witnesses are stored in the JSON.

For the specific additional condition that the single changed slot match the changed slot at the neighbouring face, the diagonals obey `d(c+e_j)=d(c)+e_j` in the quotient F2^3/<111>. Reflections across an interface flip the corresponding vertex bit, which proves this relation. The quotient translations commute; a connected rectangular array permits exactly four such aligned fields, one for each root choice, via `d(c)=d(0)+(c mod 2)`. This is an optional slot-coherence constraint, not imposed by old gluing or by existence of the new code network. Even aligned slots have the rank loss above; the change is not merely free state propagation in the old space.

## 5. The new reconnection interface and its internal cycle space

**New adopted model.** Choose h(c) and d(c) independently for each cell. On its six physical slots use `σ_d G_h`. Match the same physical slot indices to neighbours as in CP07. Equivalently, retain G_h in the original labels and rewire its interfaces to the star tetrads with the explicit σ ordering. Do not equate this construction with a simultaneous passive relabeling of the entire old network, which would keep all old constraints and dimension. Here the matched label sets actually change.

### 5.1 Parity and conditional transfer

Each pair of physical ports is now a codeword, so orthogonality to it forces their bit parities to agree. All six face parities are therefore equal to p. A union of three tetrads has only the zero word and the three pair-union octads as codewords fully contained in it: minimum distance eight excludes weight four; any weight-twelve word in the union would be the whole union and has odd intersection with the union of one of its tetrads and one external tetrad, impossible by self-duality. The support dimension is two. The projection onto any other three ports has dimension ten. Since common parity imposes two equations on twelve input bits, that projection is precisely every common-parity input. Each such input has four completions differing by the even constant combinations on the remaining three ports. This proves the general statement for every choice of three ports, not only the directional sweep.

At p=0 each port can be written `f(u,v)=c+r u+s v` (the four positions ordered as CP08). The pair (r,s) is its two-bit slope. At p=1 include `+p u v`. There are two free constant outputs after the three input constants are specified; the outgoing slopes are unique. For each of the eight (h,d) cases, all 4,096 local words are checked. **The even-parity slope transfer is identical, bit-for-bit, to CP08 in the very same physical slope frames**, for all four d. This is stronger than a weight-enumerator comparison: the actual matrix columns are `[42,55,47,22,37,62]` for h=+ and `[31,41,26,61,59,21]` for h=−. Therefore the exact hexacode equivalence and inverse threefold transfer proved in CP08 remain available.

### 5.2 Global dimension and local extension

For a rectangular array a×b×c write N=abc and S=ab+bc+ca, the number of incoming ports (also the number of outgoing ports); the cell graph has E=3N−S internal edges. Connectedness forces a single common parity p. Once the external incoming port words are chosen (3 free bits each plus the common p), a directed sweep gives all outgoing slopes and two further independent constant bits per cell. Thus the global binary dimension is exactly

    d_new=2N+3S+1.

This works for arbitrary h,d fields, not only aligned ones. In addition any local word extends to a whole finite rectangle or infinite lattice: start at the desired cell and extend in increasing Manhattan distance. Each next cell has at most three already assigned neighbour ports, all sharing the same p. The three-port projection lemma supplies an extension, even if its given ports are on a mixture of sides. No separate global chirality or diagonal selection is imposed by existence of states.

For zero exterior state, p=0. Starting with zero incoming slopes, the directed transfer forces zero slopes everywhere. The only remaining states are constant four-bit ports on internal edges, shared by both endpoints, with an even number at each cell. This is exactly the binary cycle space of the connected cell graph. Its dimension is E−N+1 (choose a spanning tree, with one independent cycle per nontree edge). All such cycles are sums of elementary coordinate squares: the grid is the one-skeleton of a contractible cubical box, whose first mod-two homology vanishes; equivalently paths can be moved across elementary squares to cancel cycles. The finite verifier also constructs the elementary square modes and checks the exact spanning rank for every executed box. Hence

    d_internal,new=2N−S+1,
    d_boundary,new=4S.

The boundary is self-orthogonal because internal pairings are counted twice and each local code is self-dual; its dimension is half of the 8S exterior bits, proving self-duality. Compare CP07: `d_old=N+3S+a+b+c−1` and `d_internal,old=(a−1)(b−1)(c−1)`.

| Cubical box | Old total dimension | New total dimension | Old invisible state dimension | New invisible state dimension | Boundary dimension (both) |
|---|---:|---:|---:|---:|---:|
| 1³ |12|12|0|0|12|
| 2³ |49|53|1|5|48|
| 3³ |116|136|8|28|108|
| 4³ |219|273|27|81|192|
| 6³ |557|757|125|325|432|

This is a change in internal connectivity, not an increase in externally visible dimension. It does not by itself generate energy, signals or physical motion.

### 5.3 The inherited loop signs still descend

Use CP08's sums of local cubic forms q,b,a (weights divided by four, pair-intersections divided by two, triple-intersections modulo two). For a zero-boundary compact cycle mode k, let E_k be its occupied internal edge set. Each full port on an edge contributes four occupied bits at both endpoints. Therefore q(k)=2|E_k|=0 modulo two. For a globally admissible state x with common parity p, b(k,x)=p|E_k| modulo two; any even-degree edge set in the bipartite grid has even cardinality, so this is zero. Triple intersections with k cancel in pairs at internal faces, so a(k,x,y)=0. Thus the polarization identities imply q,b,a descend to the boundary quotient, just as in CP08, now for the cycle kernel. This is a mathematical central-product convention retained from CP08, not a new physical phase transport law. Exact tests use all constructed square modes and every global basis vector in selected smaller boxes, plus sampled associator pairs; the general proof is not inferred from samples.

## 6. The diagonal field is a new kind of information

The even transfer retains h exactly, so the CP08 directional inverse can still recover every handedness in any finite rectangular box using the even slope probes. The chosen nearest sextet d is completely absent from those probes. To see where it goes, retain the common parity p and the six-bit input slope x. Direct enumeration yields the full local rule

    y = T_h x + p b_{h,d},
    sum(six port constants) = ell_{h,d}(x) + p k_d .

All operations are binary in CP08's slope coordinate order. The constants are the value at the first point in each port's four-point ordering. Exact integer encodings of b, the linear mask ell, and k:

| h | d=0 | d=1 | d=2 | d=3 |
|---|---|---|---|---|
| + | (63,63,0) | (33,5,1) | (10,40,1) | (20,18,1) |
| − | (63,63,0) | (10,18,1) | (20,5,1) | (33,40,1) |

The b differences from d=0 are exactly the nonzero vectors in the same balanced plane `E=span_F2{30,43}` used in CP08 to normalize the port frames. (The entries of ell are masks of the six input bits.) Thus the *difference* in odd source at any cell can freely range over that two-bit plane. Under CP08's fixed normalization, E is the common F4 scalar repeated into the three ports. The even matrix `T_h=P+ω^{±1}J` has `im(T_h-I)=E`. This identifies the new source with the existing balanced direction without assigning it an external physical meaning.

### 6.1 Exact rank of the boundary odd-source map

Fix the h field. Compare two d fields, p=1, with the same incoming external slopes. The local differences obey (in the common normalized F4 frames)

    y_i(c) = x_i(c) + Δ(c),  i=0,1,2,
    Δ(c) = (ω^{h(c)}-1) sum_i x_i(c) + δ(c).

Here δ(c) is the difference of the two local odd sources; at each cell its four choices are in bijection with the four d values relative to any chosen reference. Directed causality makes the map δ↔Δ a bijective linear map: prescribe Δ and solve for δ using earlier incoming differences; or prescribe δ and sweep to get Δ. Incoming exterior differences are zero. Along each line of cells parallel to axis i the outgoing difference is the sum of Δ along that line. The boundary slope difference is zero iff every axial line sum is zero.

The simultaneous line-sum kernel is the tensor product of the zero-sum subspaces in the three directions. To see this, decompose each one-dimensional index space into its zero-sum hyperplane and any complementary vector of nonzero sum; the three contractions require only the tensor of the three hyperplanes to survive. Hence its F4 dimension is K=(a−1)(b−1)(c−1). The binary rank of the exterior odd-source map is exactly

    rank = 2(N−K),    nullity=2K.

This is valid for every h field, not just random instances, because the causal change of variables was invertible regardless of h. The script computes the binary columns of the actual sweep and confirms this theorem for seven sizes with independently selected h fields. E.g. n=2: rank14/nullity2; n=3: 38/16; n=4: 74/54; n=6: 182/250. It also tests the affine source formula on 448 deterministic random fields. The invisible Δ profiles can be generated by products of two-point zero-sum vectors in each axis, not by the same state-cycle modes of §5; these are distinct inverse problems.

### 6.2 Complete boundary codes cannot recover every d field

For any fixed h,d and any parity and incoming slopes, the slope sweep determines all port slopes. The local constant sum equations form the ordinary cell-edge incidence system on the internal constant bits. For a connected graph its only consistency equation is that the sum of all exterior constants equals the XOR of all local right-hand sides; for any satisfying exterior assignment the internal constants can be solved, with cycle freedom. This gives a direct construction of the full boundary code, of dimension 4S.

More specifically, for fixed h the complete code is determined by the exterior odd slope offset b (outgoing slopes for p=1 and zero incoming slopes) and just **one more bit** κ, the sum of exterior constants for that reference. Proof: the even slope graph is fixed by h and independent of d. For an even boundary word, pair it with any odd reference of zero input slope. With f=c+r u+s v and f'=c'+r'u+s'v+uv, the dot product on a single four-point port is `c + r+s + r s'+s r'` modulo two. Summing over all ports and using self-duality fixes the sum of even exterior constants uniquely from the even slopes and the odd reference slopes. Thus the entire even subcode is fixed by b. The odd coset is specified by one reference word modulo that subcode: two references of the same slopes and constant sum differ by an even zero-slope word with even constant sum, which always belongs to the even subcode by the incidence argument. Therefore (h,b,κ) is a complete descriptor of the labelled boundary code in this model. No claim is made that a single physical measurement produces this descriptor.

For any fixed h and odd offset, there are 2^(2K) diagonal fields giving that offset. At most two distinct full boundary codes arise in this fiber. Whenever all three side lengths are ≥2, K≥1 and collisions necessarily exist. For 4³ the rank bound gives a very large number of indistinguishable possibilities, even though CP08 chirality was uniquely reconstructible. The additional κ bit may distinguish some but not all fields. We did not classify its values on the entire affine fiber.

Two explicit collision witnesses are preserved in JSON. In an eight-cell (2³) box with a fixed h field `[+,+,+,−,+,−,−,−]` in lexicographic cell order, `d=[0,0,0,0,0,0,0,0]` and `d=[1,3,3,3,3,3,3,1]` have exactly the same complete 48-dimensional binary boundary code, despite differing in every cell. The script verifies equality by projecting the exact nullspace of the full binary interface equations, and separately via the parity/slope/constant sweep. A 4³ witness differs in 24 cells and has the same entire 192-dimensional boundary code. Thus these are not just indistinguishable sampled responses, nor equal dimension counts. The new diagonal information is recoverable only in aggregate from this boundary unless more measurements/constraints are adopted.

## 7. Verification, reproducibility and limitations

The experiment uses Python, NumPy and SymPy, with binary masks and exact integer/rational matrices. It reads the preserved CP06/07/08/09/11 result files and records their hashes. The main checks include:

- 85,750 axis-preserving sextet candidates across both signs; 120 exact octad-union checks on nearest sextets; 48 geometric-transversal checks; all four nearest CP11 sets matched.
- Four exact order-three lattice operators, four integral-basis tests, four distinguished quotient changes, 786,240 short-line image checks, 4 exact channel commutations and 4 rank-four adjacency commutators.
- 64 partial/full switch intersection comparisons; 300 two-cell constraint comparisons including explicit failed old-state witnesses.
- 32,768 full local words, 1,024 parity/slope formula comparisons, 8 exact CP08 slope matrix equalities.
- 278 network rank instances (including all 256 diagonal fields on one four-cell plaquette with a fixed sign pattern), 1,246 elementary square mode checks, 66 cell projection ranks; selected boundary self-duality and phase checks. Largest network rank test 6³.
- Seven odd-source rank/nullity comparisons, 448 affine-field checks, two complete boundary collision certificates, ten independent sweep-versus-nullspace boundary comparisons plus the collision checks.

Counters in JSON distinguish finite checks and counted instances; they are not independent proof counts. Run from the cumulative archive:

```bash
sha256sum -c SHA256SUMS_checkpoint_12.txt
OPENBLAS_NUM_THREADS=1 python monster_reconnection_experiment.py
```

Preserve the distributed JSON to compare bytes. The experiment writes only `monster_reconnection_results.json`. Prior 44 ZIP entries remain unchanged; no GitHub repository files or earlier source documents are modified. External references support the classical mathematical ingredients, not an assertion of novelty for the new registration or network. No independent review, new `mmgroup` comparison, spin lift of these four nearest operators or physical simulation is included. We have not derived binary reduction, the new σ interface or a diagonal-selection law from the continuous TriOctagon equations. In particular the new geometry-dependent boundary inverse is a property of an explicitly adopted finite-field code attachment, not evidence for a physical field theory or for the necessity of the Monster.

**Disposition.** CP11's precise local regrouping question is answered constructively and negatively in complementary senses: the four closest sextets are generated by a simple antipodal exchange law, but this law is not an automatic operation of fixed-port gluing. The star-centred frame supplies the classical nonmonomial lattice stage with a purely geometric choice of transversal; the remaining missing selection is the physical/dynamical reason to choose it and the phase/lattice constraints themselves. A productive next checkpoint is to use the new source/line-sum separation to test a *specified* local update law on unmarked cells that changes d while conserving an agreed boundary descriptor. The theorem already gives exact candidates for local invisible changes (in Δ coordinates), and a remaining one-bit constant obstruction to check. Separately, the nearest O_d operators can be lifted explicitly to the CP09 spin gauge and tested as replacements for CP10's more distant lattice generator. Do not treat either direction as proving the exceptional group must exist from the native recurrence.

## References and internal authority

[1] *Miracle Octad Generator*, https://xenon.stanford.edu/~hwatheod/mog/mog.html — sextet/coset characterization, classical count 1771. Consulted HTML/search extract.

[2] Related standard Golay sextet/trio incidence material: https://www.ams.org/journals/tran/2010-362-03/S0002-9947-09-04726-6/S0002-9947-09-04726-6.pdf — search extract confirms seven sextet refinements of a trio. Full PDF not reviewed in this checkpoint; not used as proof of the geometric classification.

[3] *Decoding the Golay code by hand*, introduction, https://giam.southernct.edu/DecodingGolay/introduction.html — classical MOG parity/hexacode correspondence.

[4] Martin Seysen, *A computer-friendly construction of the monster*, arXiv:2002.10921v5 (2025), https://arxiv.org/abs/2002.10921 — classical nonmonomial block/lattice/spin construction; CP10 documents the formula and inspected source pages. This checkpoint uses the retained CP10 column convention and independently tests the nearest-frame lattice stage. It does not claim to reproduce the whole source paper or newly check its entire Griess multiplication.

Internal authorities: CP06 §1–3 (star/path registration, native integer coupling); CP07 (fixed and normal gluing); CP08 (local slope transfer, boundary inverse, phase descent); CP09 (lattice basis); CP10 (classical nonmonomial block); CP11 §6 (six-port obstruction and exhaustive optimum). The underlying source paths and hashes remain preserved in the cumulative archive.
