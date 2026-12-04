# From vesica–octagon geometry to a chiral cube realization of the Golay code

**Exploratory research note — 3 December 2026.** Status: exact finite construction and bounded verification; not a proof of a new origin of the Monster group. The geometric realization of the complementary Hamming codes below was developed in this investigation; priority relative to the literature has not been established. Turyn's construction and the Leech lattice congruence construction are classical.

## 1. Geometric starting point

The supplied drawing is a sketch, not a metrically exact construction. Idealize its overlapping equal circles as a standard vesica piscis (radius equal to centre separation). The centre–intersection triangles are equilateral. They provide 60° turns; a regular octagon provides 45° turns. Their generated angular subgroup is 15° Z modulo 360°. Equivalently, three regular octagons rotated through 0°, 120°, 240° give 24 distinct directions

    theta(j,k) = 120 j + 45 k (mod 360),  j=0,1,2; k=0,...,7.

This agrees with the 15° / 24-position historical lattice documented in TriOctagon Atlas 02. The existing exact 3→12 covering and folded three-octagon shell are distinct objects; they are not asserted to be equivalent to the construction here. The sketch's angular subtraction 360°−4·15°=300° is a numerical correspondence in degree units, not a dimension identity forced by Euclidean geometry.

Use a cube with eight vertices V=F₂³. Label the 24 coordinates by (j,v), where j is an axis and v is a vertex. Such a pair uniquely specifies the face normal to axis j that contains v, and hence a face–vertex incidence. There are three eight-coordinate blocks (the three pairs of opposite faces), or two twelve-coordinate blocks (the two vertex parity tetrahedra). The regular octagon directions can be labeled by the cube vertices via a cyclic Gray ordering k→k XOR (k>>1). This identification is a choice, not an isometry or a consequence of the supplied picture. The 24-dimensional space uses independent formal basis elements indexed by these incidences, not the three-dimensional Euclidean span of their spatial locations.

## 2. The complementary codes have an exact cube description

Let C be the span of the all-one word and the three coordinate-bit functions on the eight vertices. It is the affine-function code RM(1,3), the extended binary Hamming [8,4,4] code. Its fourteen weight-four supports are the affine planes of F₂³ (not all are ordinary Euclidean planes in the cube).

Choose one of four body diagonals, connecting v and its bitwise opposite v⊕111. The star S(v) is the set of v and its three edge neighbours. The six shortest edge paths joining the diagonal endpoints each have three steps and visit four vertices. Partition the paths according to the sign of the determinant of their three ordered displacement vectors. Each sign has three paths; reversing the traversal leaves this sign unchanged. The three path indicator words of one sign XOR to the all-one word.

Define D as the binary span of the all-one word, the star indicator, and any two of the three path indicators of one chosen handedness. Choosing the other endpoint gives the same D (its star is the complementary star and path supports do not change).

**Exact claim:** These choices produce eight distinct complementary extended Hamming codes D, with C∩D={0,1}, and exhaust all coordinate relabelings of C satisfying this intersection condition.

Analytic verification for the base positive-handed branch, with vertices numbered by their three bits:

- Star at 0: {0,1,2,4}, indicator integer 23.
- Path x,y,z: {0,1,3,7}, indicator 139.
- Path y,z,x: {0,2,6,7}, indicator 197.
- All-one indicator: 255.

The three four-sets have pairwise intersection size two. Their indicators and the all-one word are mutually orthogonal over F₂ and have weights divisible by four, so their span is doubly even. The XOR-of-vertex-labels linear map σ sends every word of C to zero. It sends the three weight-four generators of D to 7,5,3, which are linearly independent in F₂³. The all-one word maps to zero. Hence D has dimension four, kernel of σ on D is exactly the constants, and C∩D is exactly the constants. The nonzero weights of D are 4 and 8; all-one is its only weight-eight word. Its weight distribution is 1+14z⁴+z⁸. Cube isometries preserve C, and transport the construction to all diagonal/handedness branches, proving these properties for each.

The eight branches are distinct: each contains exactly the two opposite stars of its chosen diagonal, and the two path handedness choices differ. The attached Python experiment also exhausts all 8! coordinate permutations of C, finds 30 distinct codes, and verifies that exactly eight meet C only in the constants. They are exactly the eight constructed above. This last exhaustiveness claim is finite computational verification, not a literature priority claim.

## 3. Why three blocks matter under the gluing rule

Use Turyn's classical rule

    G = {(a+c, b+c, a+b+c): a,b ∈ C; c ∈ D},

with addition in F₂. Here the XOR of the three blocks recovers c. The map is injective, so G has dimension 12 and 4096 words. Both C and D are doubly even self-dual codes. Pairwise orthogonality of the twelve generators of G follows by cancellation between the blocks; their individual weights are divisible by four. Therefore G is doubly even and self-dual.

For minimum weight, if c∈C, then c=0 or all-one. All three blocks lie in C, and any nonzero word has either two nonzero blocks (at least weight 8) or one nonzero block equal to all-one (weight 8). If c∉C, every block is nonzero and even-weight. The only possible total below 8 would be three weight-two blocks; even that is impossible, because their pairwise XORs lie in C, forcing their supports to be equal or disjoint. Their total XOR then has weight 2 or 6, contradicting the weight of c in D. Hence the minimum is 8, achieved by (a,0,a) for a weight-four word a∈C. By the uniqueness of the extended binary [24,12,8] code up to coordinate permutation, G is the Golay code.

There is also a limited explanation of the number three. Extend this specific rule to t blocks:

    G_t = {(a_i+c) for i=1,...,t: a_i∈C, XOR_i a_i=0, c∈D}.

For odd t, the kernel is trivial (dimension 4t); for even t, the constant all-one choice creates a one-dimensional kernel (dimension 4t−1). Thus t=2 cannot be self-dual at length 16 under this rule, whereas t=1 is self-dual but has minimum 4. At t=3, both self-duality and minimum 8 hold. More generally, for odd t≥5, a nonconstant shared c has at least two occupied bits in every block; a constant c reduces to the previous C-code argument. Minimum 8 is achieved using two identical nonzero C blocks. The first successful block number is three, but later odd block numbers also work. This is conditional on the chosen gluing rule. Separately, the binary Hamming bound excludes a self-dual code of minimum ≥8 at lengths 8 and 16: a radius-three ball has 93 or 697 words, respectively, exceeding 2^(n/2) at both lengths.

## 4. Verified symmetry and negative controls

All eight branches have weight distribution 1+759 z⁸+2576 z¹²+759 z¹⁶+z²⁴. All are self-dual, and the three eight-coordinate blocks are octads. There are 1232 dodecads meeting those blocks in a 4+4+4 split. However, the particular dodecad candidate given by the cube's parity tetrahedron repeated across the three blocks is NOT in G. Its block XOR is a nonconstant word of C, hence cannot belong to D. The user's 12+12 partition still indexes the symmetric-tensor count, but must not be called a Golay dodecad in this registration.

The 24 proper cube rotations act on the branches as two orbits of four (fixed handedness). The full 48 cube isometries act transitively on all eight branches and reverse handedness under reflection. A single branch has six proper cube rotations preserving its code. The finite test verifies the induced coordinate permutations, not merely the symmetry of the drawing.

For the chosen Gray registration, only the angular shifts 0°, 120° and 240° preserve G. This is not an accident of the choice for the full 15° shift: an order-24 cycle cannot belong to M24, the coordinate automorphism group of the Golay code (see ATLAS). This does not exclude signed or more general lattice operations, and is not a claim about all possible cube representations.

Negative control: replacing D by C gives 42 weight-four words in the 4096-word glued code. Hence three eight-blocks alone, or merely copying the same geometry three times, do not yield the Golay code. The complementary relation is essential to this construction.

## 5. Classical bridge to the Leech lattice, checked on the constructed code

Use the standard integer-coordinate Leech construction. Let L consist of x/√8, for integer x with all coordinates of the same parity m∈{0,1}, satisfying (x−m·1)/2 mod 2 ∈ G and Σx_i ≡4m (mod 8).

For completeness, this is a lattice: sums of two odd representatives introduce the all-one codeword, which is in G; the other additions and negatives preserve the congruences. Its even-coordinate sublattice has index 2^(24+12+1)=2^37 in Z²⁴: the even restriction contributes 24 bits, code membership of x/2 contributes 12, and the remaining sum congruence contributes one. The odd coset is nonempty, so adding it halves the index. Scaling by √8 in each of 24 dimensions yields covolume 2^36/(√8)^24=1.

Its squared norms are even: for even x=2z, Σz_i²≡wt(z mod 2)≡0 mod 4. For odd x=1+2c+4k with c a 0/1 codeword, the sum congruence forces Σk_i odd; then Σx_i²≡24+8wt(c)+8Σk_i≡0 mod 16. There are no squared-norm-two vectors: in the integer normalization that would require Σx_i²=16. Odd coordinates already contribute at least 24. In the even case, a single ±4 fails the sum congruence, while four ±2 fail the code's minimum-weight condition. Thus the lattice is positive-definite, even, unimodular, rank 24 and rootless: the classical characterization of the Leech lattice.

The experiment actually enumerates the 196560 squared-norm-four vectors, with exact integer coordinates, checks their congruences, squared norms, distinctness, and antipodal closure:

| Shape (before division by √8) | Count |
|---|---:|
| Two ±4 entries, otherwise zero | 1104 |
| Eight ±2 entries on an octad, with even sign parity | 97152 |
| One ∓3 entry, 23 ±1 entries, Golay signs | 98304 |
| Total | 196560 |

These are classical counts, not new discoveries. They follow from the code construction and the lattice rule; the computation reproduces them on our chosen labeling.

## 6. What this establishes about the Monster, and what remains open

The known decomposition of the 196884-dimensional unital Griess algebra under the relevant involution centralizer is 300+98280+98304. Its first summand is the symmetric square of the 24-dimensional Leech space, the second is indexed up to sign by opposite pairs of minimal vectors, and the third has dimension 24·4096. In our cube labeling, Sym²(R²⁴) decomposes by the two tetrahedral incidence classes as 78+144+78; equivalently by the three eight-blocks as 3·36+3·64=300. These are counts of formal symmetric-tensor coordinates, not angular degrees.

The route is therefore an exact geometric realization of inputs to a classical exceptional-code and lattice construction. It is not yet an explanation of why the Monster's algebraic multiplication exists, why its larger symmetries occur, or why the vesica geometry must select these algebraic rules. The 3D-to-24D labeling, binary affine and path-code rules, Turyn gluing, and lattice congruences are explicit additional decisions. The actual Monster construction requires the Griess multiplication or equivalent vertex operator algebra structure; dimensions alone cannot establish it.

A focused follow-on is to compare the cube's explicit diagonal/handedness gluing operation against the existing TriOctagon chiral and covering operators, looking for a map that preserves operations rather than merely matching counts. Do not silently identify historical geometry with the published folded shell. No repository files have been changed.

## Reproduction and references

- `monster_cube_experiment.py`: standard-library Python; enumerates every stated code branch, symmetry, and the minimal shell. Run `python monster_cube_experiment.py > monster_cube_results.json`.
- `monster_cube_results.json`: actual output from the executed script.
- TriOctagon Mathematical Atlas 02, §11 (historical 15° / 24-node lattice and current covering distinction): https://github.com/pzychozen/trioctagon-physics/blob/main/research/mathematical_atlas/entry_02_cycle_covering/TRIOCTAGON_ATLAS_02_3_TO_12_COVERING_SOURCE_PACKET_v0.1.md#L355-L366
- TriOctagon Mathematical Atlas 03, §13 (historical opposite tetrahedra): https://github.com/pzychozen/trioctagon-physics/blob/main/research/mathematical_atlas/entry_03_folded_geometry/TRIOCTAGON_ATLAS_03_FOLDED_GEOMETRY_SOURCE_PACKET_v0.1.md#L491-L501
- Error Correction Zoo, Extended Golay code (uniqueness, Turyn construction, references): https://errorcorrectionzoo.org/c/extended_golay
- MathWorld, Leech Lattice (classical minimal-vector families): https://mathworld.wolfram.com/LeechLattice.html
- ATLAS, Mathieu group M24 (conjugacy classes and element orders): https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/M24/
- Seysen, *A fast implementation of the Monster group: The Monster has been tamed*, §2 and §5 (Griess representation decomposition): https://doi.org/10.1016/j.jaca.2024.100012
- Miyamoto, *A new construction of the moonshine vertex operator algebra over the real number field* (established VOA route to the Monster): https://annals.math.princeton.edu/2004/159-2/p02
