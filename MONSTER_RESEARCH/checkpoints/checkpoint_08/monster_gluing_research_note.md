# Monster research — checkpoint 07
## Unbounded cubical gluing, chirality transport, and boundary codes

3 December 2026 · exploratory mathematics · continuation of checkpoint 06

**Result.** Face-sharing copies of the two geometrically registered Golay codes have two very different global behaviours depending on what is identified across a face. Full identification of the three vertex channels is rigid: an orientation mismatch around a loop removes two binary degrees of freedom everywhere, and only layered sign fields (in a specified absolute-parity frame) preserve the full twelve-dimensional local space. Identifying only the channel normal to each shared face instead gives an extensible, volumetrically growing family of exact linear spaces, for arbitrary handedness assignments. All local codewords extend in that second model. Its finitely supported modes are reflection-neutral, and the exterior ports form a self-dual boundary code. A single interior sign reversal changes that boundary code by exactly two dimensions, regardless of box size. These statements are proved below; finite calculations independently verify their consequences. This is a conditional geometric coding result, not a derivation of the Monster's necessity or a physical field law.

## 1. Retained mathematics and the two new attachments

Checkpoint 06 constructed two codes from cube vertex stars and the two handedness families of shortest antipodal paths. We retain the cube vertex labels `v=0,...,7` representing three binary coordinates, and the 24 incidence labels `8i+v`, with channel index `i=0,1,2`.

Write `C` for the binary span of the eight closed cube neighbourhoods, and `D_+`, `D_-` for the binary spans of the twelve shortest antipodal paths of each determinant sign in the 0/1 embedding. They have dimension four and are self-dual doubly even `[8,4,4]` codes. Let `I` denote their common subspace:

    I = D_+ ∩ D_- = span{255,105} = {0,105,150,255}.

Here 255 is the all-one word and 105 is the even-parity tetrahedral word. Integers encode binary masks; they are not numerical field amplitudes.

For `h` in `{+1,-1}`, the retained extended Golay registration is

    G_h = {(a+c, b+c, a+b+c): a,b in C, c in D_h}.

Every addition is over F2. Its two moving coordinates can be recovered from the three blocks `w0,w1,w2` by `a=w1+w2`, `b=w0+w2`; its balanced coordinate is `c=w0+w1+w2`. The formula is invertible. The common subcode `G_+ ∩ G_-` has dimension `8+2=10`. These are labelled realizations of the classical extended Golay code, not two inequivalent exceptional codes. See checkpoint 06 §§1–3 and the classical Turyn construction.

**Source reproduction.** The executable reconstructs the stars and paths from cube adjacency and permutation determinants, then compares all three eight-coordinate codeword sets and both 4,096-word Golay hashes against checkpoint 06. Both hashes match. This avoids replacing the retained carrier or silently choosing another sign convention. The previously derived binary moving operator remains `K=(L3 mod 2) ⊗ (I+A)` where `A` is cube adjacency and `L3` is the native integer triadic coupling. No continuous recurrence is run here.

**New geometric carrier:** the cells are the elementary cubes with integer lower corner `n ∈ Z³`; a cell's local vertex `v` has physical position `n+v`. A finite test box has `n_x × n_y × n_z` cells, with positive integer side counts. This regular cubical incidence network is a deliberately chosen idealization of a possible unbounded continuation. It is not a recovered six-sphere packing, a proof of the user's exact curved-surface geometry, or an identification of the historical spherical arc labels with physical field directions. The cube is a cell in a tessellation, not an enclosing box cutting off the infinite structure.

The local state of each cell is a word of its assigned code `G_h`. We compare two distinct new interface rules:

1. **Full vertex identification:** at a shared face, identify all three channels at its four physical vertices (12 bits). Equivalently there is one triple of bits at each global lattice vertex. No other constraints are imposed beyond membership of each cell in its code.
2. **Normal-channel identification:** for a face perpendicular to axis `i`, identify only the four bits of channel `i` at the corresponding vertices. Tangential channel bits belong to their respective cells and are *not* identified. Each of the 24 local bits belongs to exactly one of the six normal-channel face ports. The channel/axis association is an additional registration choice, not a recovered physical meaning of the original 24 labels.

Neither rule is imposed on the native TriOctagon implementation. We will not call them equivalent. They give different global state spaces.

## 2. Full identification: one face is sufficient to transmit a whole local word

Let `F_i^b` be the four-vertex mask of side `v_i=b`. For each of `C,D_+,D_-`, restriction to any `F_i^b` is bijective onto all 16 four-bit words. One proof is that the code dimension is four and the minimum nonzero weight is four; a kernel word would have to be exactly the opposite face mask. None of the three codes contains a square face mask, as follows from their explicit support lists in checkpoint 06. The six restriction maps for each code are also checked directly in the executable.

The decomposition into `(a,b,c)` is coordinatewise, so restricting `G_h` to all twelve bits on a geometric face is likewise bijective. Thus every single face admits every possible face word in either sign. **A face observation cannot distinguish the sign by itself**, but once a sign is chosen, the face specifies the entire neighbouring cell.

This produces a well-defined invertible matching map for any two neighbouring cells. Consistency of many such matches depends on loops, not just on pairwise existence.

### 2.1 Absolute-parity registration

It is useful to distinguish local geometric handedness `h(n)` from handedness in a common parity coordinate frame. For a cell with lower corner `n`, relabel its local vertices by

    p = v XOR (n mod 2).

This is the parity of the global physical vertex, independent of which adjacent cell represents it. Flipping one binary vertex axis is a reflection in the cube, preserving C but exchanging the two D families. Therefore in the parity frame the sign is

    τ(n) = (-1)^(n_x+n_y+n_z) h(n).                         (1)

This change of frame does not introduce an extra physical reflection or a change in the cell's codeword. It expresses an existing local assignment in common coordinates. The code `C` is invariant under all eight such label translations. Both of these assertions are checked exactly.

When neighbouring cells have the same τ, their entire parity-frame word must agree: they belong to the same code, and agree on four vertices of a face, which fixes all three scalar words. In particular, the moving coordinates are always the same parity-frame words across the whole connected box or infinite lattice, regardless of τ. This gives precisely eight global moving bits.

The fixed coordinate belongs to D_τ. If τ differs across a face `F_i^b` (now a face in parity coordinates), define `T_i^b : D_+ → D_-` by requiring equality on that face; the reverse map is its inverse. Both maps fix every word in I.

### 2.2 The quotient is a three-cycle transport

Use the following ordered bases, whose first two elements span I:

    B_+ = (255,105,29,39)
    B_- = (255,105,53,141).

A coordinate vector is encoded as an integer whose bit 0 is the first basis coefficient. The exact columns of each `T_i^b` in these bases are:

| Axis i | Side parity b | Four columns (decimal masks) | Two quotient columns |
|---:|---:|---|---|
| 0 | 0 | 1,2,4,8 | 1,2 |
| 0 | 1 | 1,2,6,9 | 1,2 |
| 1 | 0 | 1,2,14,7 | 3,1 |
| 1 | 1 | 1,2,15,4 | 3,1 |
| 2 | 0 | 1,2,8,13 | 2,3 |
| 2 | 1 | 1,2,11,15 | 2,3 |

This small table is obtained by matching actual four-bit face restrictions of the four basis words. The executable checks all 192 forward/reverse matches and the quotient columns, not just the group order. In the quotient by I, choose

    R = [[1,1],[1,0]],   R² = [[0,1],[1,1]],   R³ = identity.

The quotient map for `+ → -` along axis i is `R^i`, independent of side parity. For `- → +` it is `R^(-i)`. Equal signs give the identity. `R` and `R²` cycle the three nonzero quotient values and fix no nonzero value.

This is a finite-field transport law induced by the registered face matching. It is **not** the native spatial C3 rotation, checkpoint 05's lifted Monster 3C element, or Monster 3A triality; an identification would require an additional explicit intertwining map.

## 3. Loop consistency forces layers or loss of the distinguishing information

### Theorem 1: elementary loop classification

An elementary square in the *cell adjacency graph* passes through four cells around a lattice edge. Let their signs τ be read cyclically. Its holonomy is the composition of the four face matching maps. The two opposite edges use the same axis and the same absolute face parity. Exactly six of the sixteen sign assignments have identity holonomy: two uniform assignments and four straight two-and-two divisions. The other ten assignments have fixed space exactly I.

**Proof.** In a uniform square there are no transitions. With a straight division, two transitions occur along the same axis and same face parity, and their maps are inverses. In either case the full holonomy is the identity. With one minority sign, the two transitions occur along different axes i,j. Their quotient exponent is ±(i−j) modulo three, nonzero. With alternating signs, there are four transitions and the quotient exponent is ±2(i−j), also nonzero. Thus any fixed vector must have quotient zero. Conversely every element of I is fixed by each transport. This proves all cases, including the shear terms on I, without assuming that an identity on the quotient would imply full identity in other settings. QED.

For example, signs around the loop (in the common parity frame):

    + +       + -       + -       + +
    + +       + -       - +       + -
    uniform   straight   crossing   corner
    full      full       I          I

The full finite check covers three axis pairs, four possible pairs of face parities, and all sixteen assignments: 192 loop configurations, 72 flat and 120 nonflat. All 3,072 quotient-state actions were checked independently against the additive exponent formula. This is a binary holonomy calculation; it does not assign curvature or physical energy to spacetime.

### Theorem 2: global rigidity in a rectangular box or Z³

For a fixed τ field, the solution space under full vertex identification has dimension twelve if τ depends on at most one of the three coordinates. Otherwise it has dimension ten. On the infinite lattice, dimension refers to the actual finite-dimensional space of all globally consistent configurations in this model.

**Proof.** If every elementary square is flat, any sign change along axis i must extend to every parallel i-edge in the same transverse plane, because an adjacent square forces the opposite edge to change and both perpendicular edges not to change. If any perpendicular sign change exists elsewhere, its extending plane intersects this plane, creating a nonflat square, a contradiction. Hence sign changes occur in at most one axis direction; their sequence along that coordinate is arbitrary. Conversely such a sign field gives only flat elementary squares. The same proof works in a finite rectangular box, with the vacuous cases of axis length one included.

For the flat case, all finite loop transports are the identity: elementary squares and backtrack cancellation generate the relations of the cubical box or Z³ cell graph. Equivalently, coordinate steps in a path can be interchanged by squares, and inverse consecutive steps cancel. The fixed word at one cell has sixteen possible values; each uniquely extends along paths, consistently. Face agreement enforces agreement at all common vertices because the cells incident to any vertex are connected by faces containing that vertex. The moving word pair has 256 choices. Total dimension is 8+4=12.

If a nonflat square occurs, any global solution must take an I word at its base cell, by Theorem 1. Since every transport is invertible and fixes I pointwise, the fixed word must be the same parity-frame I word in every cell of the connected grid. All four choices do extend. Total dimension is 8+2=10. QED.

**Important consequence of the registration.** A uniform *local* sign h produces an alternating τ in all three directions, which is nonflat as soon as the box has a square in the cell adjacency graph. Conversely a constant τ corresponds to alternating local signs h. The full model does not say that every cell should have identical local chirality. It says that compatible orientation must be expressed in the common frame, and that even in that frame there are arbitrary one-direction layer sequences.

One defect from constant τ in a three-dimensional box of side lengths at least two produces a nonflat square and reduces the full global space from 4096 to 1024 configurations. It is a static compatibility obstruction, not evidence of a dynamical defect propagating at a physical speed.

### 3.1 If signs are not prescribed

Allow the local word to belong to either `G_+` or `G_-`, with no sign selected externally. For a finite box, let

    F(n_x,n_y,n_z) = 2^n_x + 2^n_y + 2^n_z - 4.

There are F flat τ assignments (three possible layer directions, the two constant fields counted three times). There are four common fixed fields in I, admitted by all sign assignments. For each flat assignment there are twelve fixed fields outside I. Every such field has a unique sign in every cell: a non-I value cannot lie in both D codes, and invertible matching cannot send it into I. Therefore distinct flat assignments give disjoint sets of noncommon fixed fields. Including the 256 moving choices gives the exact number of full global configurations in this union:

    256 [4 + 12 F(n_x,n_y,n_z)].                           (2)

The union is generally not a linear code. For a `2×2×2` array there are 256 sign assignments, eight flat and 248 nonflat, and exactly 25,600 distinct global states with unselected signs. This count was verified by enumerating all signs and all fixed root words, with independent global-vertex parity-check elimination for each sign assignment. For equal side length n the sign-choice freedom is only proportional to n in its logarithm, not to the volume n³.

### 3.2 Negative control: the moving operator alone does not transmit the completion

Under full identification, use only the eight moving parity checks of checkpoint 06 (`im K`) at every cell, i.e. allow membership in `ker K` rather than G. Then the two moving words still agree globally in the parity frame, but the balanced bit at each physical vertex is unrestricted. With `N_v=(n_x+1)(n_y+1)(n_z+1)`, the total dimension is `8+N_v`. Completing one cell to either G sign imposes only four additional linear checks on its balanced bits; it does not constrain balanced bits at any other physical vertex outside that cell. Thus merely placing cells next to one another does **not** generate the four missing global parity checks. Explicit global constraint matrices verify the dimension with and without one completed seed.

This is the key limit on the original checkpoint-06 research question: full matching propagates an already imposed local code law, not the law itself.

## 4. Normal-channel matching: a different, extensible construction

Full vertex identification overconstrains the proposed growing web. We therefore test the weaker attachment specified in §1: across each face perpendicular to axis i match only channel i's four face bits. This is the most important new modelling choice of this checkpoint. The exterior of a finite test box has unconnected ports, not artificially identified boundary vertices.

Write `N=n_x n_y n_z` and `S=n_x n_y+n_x n_z+n_y n_z`. The coefficient space before gluing has `12N` bits. There are `3N−S` internal cell faces and hence `12N−4S` scalar equality equations. Some of these equations are dependent.

### 4.1 Local corner lemma

For each vertex `p` of a cell, let `M_p=(F_0^{p_0},F_1^{p_1},F_2^{p_2})` be the mask occupying the three normal ports on the faces incident to that vertex (twelve incidence labels). Every `M_p` belongs to both G signs.

Indeed, each face mask is the Boolean function `v_i` or `1+v_i` on its axis. The difference of two such masks on distinct axes is a diagonal rectangle or its complement, in C, while the sum of all three is a parity tetrahedron or its complement, in I. This proves the claim by the moving/diagonal decomposition. Each `M_p` has weight twelve. Its complementary mask `M_{p XOR 7}` is another such word. The only codewords supported in the twelve labels of either mask are zero and the mask itself: otherwise its complement *within those labels* would be a nonzero codeword too, and two disjoint nonzero words would have total weight twelve, contradicting minimum weight eight. Consequently projection onto the three selected normal ports has dimension eleven and kernel of dimension one (the opposite corner word).

We also need the full classification of face-constant words, those with each of the six normal ports uniformly zero or uniformly one. If `c_i^0,c_i^1` are those six constants, such a word belongs to either G sign iff

    c_0^0+c_0^1 = c_1^0+c_1^1 = c_2^0+c_2^1.              (3)

To see this, the i-th channel word is an affine Boolean function `c_i^0+(c_i^0+c_i^1)v_i`. If two slopes differ, the corresponding block difference is a face mask, not in C. If all slopes agree, all pair differences are constants or diagonal rectangles and the sum is a constant or parity tetrahedron, in I. This proves both directions. All sixteen such constant-face words belong to both signs. Any three incoming constant-face bits (one face in each axis) extend to a constant-face word. By the corner projection kernel lemma, any completion of those incoming bits remains constant on each outgoing face. All eight corner masks, their projection kernels, and the constant-face classification are checked for both signs by the executable.

### Theorem 3: exact dimension for arbitrary signs

For every fixed local sign assignment on every finite open rectangular box, the dimension under normal-channel matching is

    d_N = 4S + (n_x−1)(n_y−1)(n_z−1)
        = N + 3S + n_x+n_y+n_z−1.                         (4)

**Proof.** A linear dependence among the interface equality rows specifies a subset of those rows. Each row selects one bit at each of its two neighbouring cells; different normal ports use distinct local bits. Thus the selected rows specify matched face masks, with zero on all exterior ports. At each cell the selected mask must be orthogonal to the cell's twelve-dimensional coefficient code, which is equivalent to membership in that same G sign by self-duality.

Sweep cells in lexicographic order with increasing coordinates. At each cell, the three incoming ports are fixed by earlier cells or by exterior zero. By the corner lemma, there are at most two completions, differing by the full mask of the three outgoing ports. If any outgoing port is exterior, it must be zero, and at most one completion is possible. Thus at most `(n_x−1)(n_y−1)(n_z−1)` free binary decisions exist, an upper bound on the dependence dimension.

For the matching lower bound, every elementary `2×2×2` block of cells supplies a relation: sum all 48 scalar equality rows on its twelve internal faces. At each of its eight cells the selected mask is a corner dodecad, in both G signs, so the sum vanishes. These relations are independent. In any nonempty sum of them choose the lexicographically smallest lower-corner cell of a selected block. An interface incident to that cell and internal to that block occurs in no other selected block, because any block containing that cell has componentwise lower corner no greater than that cell. Such a row cannot cancel. Hence the dependence dimension equals the number of blocks, proving (4). QED.

This gives genuine volume growth under the weaker matching rule, and all of it is exact over F2. It does not assume homogeneous signs or use random numerical rank estimates.

### Theorem 4: every local codeword extends, for every sign assignment

Normal matching does not restrict a selected cell to a proper subspace of its G sign. The restriction map from the global consistent space to that cell is surjective.

**Proof.** Suppose a linear functional on the coefficient space of a particular cell vanishes on all globally consistent states. Extend it by zero to the other cell coefficients. It lies in the row span of the interface equality constraints. Choose a representation by a subset of interface rows. The resulting matched bit masks have exterior zero; at all cells except the selected cell they belong to the assigned code, by self-duality.

We claim they are face-constant everywhere. For any other cell choose the sweep orientation (increasing or decreasing along each axis) so that cell precedes the selected cell in lexicographic order. All earlier cells are valid codewords; their incoming port masks are zero from the boundary or face-constant by induction. The corner lemma forces every outgoing port to be constant too. This shows all six ports of every nonselected cell are constant. Every port of the selected cell is consequently constant by matching (or exterior zero).

For each nonselected cell, (3) gives one common binary slope for all axes. Sum the slope for a fixed axis over *all* cells. Every shared face bit cancels with its partner and exterior bits are zero, so the sum is zero. The selected cell's slope along that axis must equal the sum of the other cells' common slopes, independent of axis. It satisfies (3) and therefore its mask too belongs to both G signs. The presumed functional is zero on its entire coefficient code. There is no nonzero annihilator of the local projection, which proves surjectivity. QED.

For an arbitrary sign field on the entire Z³ lattice, every prescribed local word at one cell extends to an infinite consistent configuration: apply the finite theorem to nested boxes and choose a compatible subsequence of their finite-alphabet restrictions (equivalently, use compactness of the product space). There is no global sign-selection obstruction in this model. The statement is about extending one local word, not arbitrary simultaneous assignments at many cells, not a uniqueness claim, and not a time-evolution algorithm.

### 4.2 Reflection-neutral localized modes

The dependence proof gives a second exact result. A normal-matched configuration on a finite box with all exterior ports zero is exactly an interface-row dependence under the identification above. Its dimension is

    d_compact = (n_x−1)(n_y−1)(n_z−1).

Its basis consists of the `2×2×2` blocks of corner dodecads. All these basis states belong cellwise to **both** chirality branches. Consequently any finitely supported consistent configuration on Z³ is reflection-neutral in this precise sense, even when the prescribed sign field varies arbitrarily. Its support can be placed in a large enough box with zero exterior ports, where the proved basis applies. This is not a statement that all infinite configurations are neutral. A chirality-distinguishing component cannot be an isolated finitely supported mode in this normal matching model.

## 5. The exterior retains a precise algebraic signature of the interior

Define the boundary code `B(h)` as the image of the normal-matched space under projection to all external normal ports, using distinct port labels even at a common physical vertex. There are `8S` such bits. By Theorem 3 and the zero-exterior kernel theorem,

    dim B(h) = d_N−d_compact = 4S.

If x,y are two global solutions, sum their local dot products over the cells. Each local dot product vanishes by self-duality. Every internal matched bit occurs twice and cancels over F2. The exterior dot product therefore vanishes. With dimension half its length, `B(h)` is self-dual. No universal minimum-distance or doubly-even claim is made for this induced code.

### Theorem 5: single interior handedness reversal is visible at the boundary

Let h' differ from h at exactly one cell (including an interior cell at arbitrary depth). Then

    codim_B(h) [B(h) ∩ B(h')] = 2.                        (5)

**Proof.** A state satisfying both assignments must belong to `G_+ ∩ G_-` at the changed cell. By Theorem 4, this imposes exactly two independent binary restrictions on the original global space. It leaves the zero-exterior kernel unchanged because all finitely supported modes belong to both codes cellwise. Its projected boundary image thus has dimension `4S−2` and lies in the intersection.

Conversely, take a boundary word in the intersection and choose extensions x for h and y for h'. The difference z=x+y matches all normal interfaces and has exterior zero. At every cell but the changed one it belongs to the original code. The proof of Theorem 4 established that a zero-exterior matched mask which belongs to its code everywhere but one cell must belong there too: sweeping forces every port to be constant, and summing slopes gives (3). Thus z is a zero-exterior global solution of the original assignment. By the compact-mode theorem, it belongs to both signs at every cell. It follows that y (and x) satisfies both assignments, so the shared boundary word came from a common global solution. This proves equality of the two images and the exact codimension. QED.

In particular, any single local sign change is detectable in the **space of allowed boundary words** even if no observation of one isolated interface distinguishes the two local codes. A specific boundary word in the intersection need not reveal the change. This is a static algebraic constraint, not an assertion of instantaneous communication, a cosmological holography law, or a proposed physical detector.

For the `2×2×2` test, canonical elimination yields 256 distinct length-96 dimension-48 boundary codes, one for each of the 256 assigned sign patterns. Every one of the 1,024 unordered pairs differing at one cell has intersection codimension two. For larger boxes we tested representative corner and interior flips, including a `4×4×4` box, whose boundary has length 384 and dimension 192. We have proved single-flip sensitivity for every size but **not** injectivity of the boundary code map for arbitrary multiple sign changes and arbitrary size. The exhaustive multi-sign census is limited to the eight-cell box.

## 6. Executed results

Both branches retain the exact checkpoint-06 hashes. All reported ranks are exact bitwise elimination over F2. Full matching is checked by independent methods: face propagation of every one of the sixteen root fixed states, and direct constraints on all physical vertex bits. Normal matching is checked in the 12N local coefficient variables, with explicit 48-row dependency vectors and, on the reported projection tests, explicit nullspace basis projections. Boundary projections are formed by evaluation of that nullspace, then reduced to canonical bases. No rank is obtained from a floating-point tolerance.

| Cubic box | Cells | Full matching, flat τ | Full matching, nonflat τ | Normal matching, any fixed signs | Normal zero-exterior dimension |
|---|---:|---:|---:|---:|---:|
| 1³ | 1 | 12 | not applicable | 12 | 0 |
| 2³ | 8 | 12 | 10 | 49 | 1 |
| 3³ | 27 | 12 | 10 | 116 | 8 |
| 4³ | 64 | 12 | 10 | 219 | 27 |
| 6³ | 216 | 12 | 10 | 557 | 125 |
| 8³ | 512 | 12 | 10 | 1,111 | 343 |

The rectangular `2×3×4` normal-matched model has dimension 110. Tests include thin strips, degenerate one-cell-thick directions, homogeneous local signs, checkerboard local signs, layered absolute signs, one-defect signs, and seeded random signs. The 8³ rank tests cover all five sign scenarios; local projection ranks are explicitly computed there for the random scenario, and for all five scenarios on the smaller boxes. These finite calculations support, but do not substitute for, the general proofs.

Principal executed check counts:

- 192 elementary loop cases; 3,072 quotient-state comparisons.
- 256 exhaustive eight-cell sign assignments checked by propagation and independent full matching rank; the same 256 checked under normal matching.
- 45 additional box/sign combinations checked by independent full matching rank and propagation.
- 301 normal-model dimension and dependence-rank checks, including 2,801 explicitly vanishing 48-row block relations and independence of each complete relation family.
- 4,270 individual cell projection-rank checks (full twelve-dimensional local freedom).
- 272 boundary code length, rank, zero-exterior kernel, and self-orthogonality checks in each category; 1,024 exhaustive eight-cell single-flip comparisons and 11 additional larger-box representative flip comparisons. A canonical boundary hash census is stored in the JSON.

These are counts of named assertions in the executable, not claims of independent research papers or distinct mathematical theorems. The random generator uses a fixed seed for reproduction. No external package is needed.

## 7. Implications and limits

The original geometric intuition of an endlessly extensible carrier is compatible with at least one precisely specified abstract incidence model. There is an important tradeoff between two requirements:

- Identifying *everything* at each face transmits the entire local state, but kills extensive degrees of freedom and restricts the distinguishing chirality to globally flat (layered) patterns.
- Identifying only a normal channel permits extensive freedom and arbitrary local signs, but its compact modes are insensitive to chirality. The latter is detectable through the global boundary constraints rather than by each isolated local interface.

Neither matching rule was derived uniquely from the original spherical/vesica geometry. Normal-channel identification is an explicitly adopted alternative, not a correction to the original native kernel. In particular there is no proof that an actual union of overlapping physical spheres would impose either identification, no continuous or nonlinear dynamics, no physical conservation law, no new Griess multiplication, and no statement about the universe. The coding constraints of checkpoint 06 remain required. The underlying Golay and self-dual code constructions are classical; this cubical attachment analysis has not undergone independent review or an exhaustive literature-priority search. The subsequent proposed coherent full cube-group lift and full classical triality sign conversion remain open. The repository has not been modified.

**Next research target.** The boundary-code map is now a testable algebraic observable of an unbounded connection. A focused next investigation could classify multiple-sign degeneracies and find what changes when normal matching is coupled to a local transport or evolution rule; distinguish boundary-recoverable global information from the reflection-neutral compact modes. In parallel, the outstanding coherent proper-cube-group lift to the Griess algebra can be addressed without assuming that the new quotient C3 is Monster triality. Neither task is claimed complete here. The overarching goal remains to identify necessary constraints, rather than insert classical exceptional structures and call their reconstruction an explanation.

## Sources and reproduction

- Checkpoint 06, `monster_selection_research_note.md`, §§1–3, 6–8 and `monster_selection_results.json`, preserved in this archive. The exact stars, path signs, common tetrahedral masks, native integer coupling and moving sector are reused; the two interface rules are new.
- Native coupling source (already pinned in checkpoint 06): https://github.com/pzychozen/trioctagon-physics/blob/73589d690cc87eec038fdb086d60e18280b5ec02/kernel_physics/dynamics.py#L1-L13 . No native source files were changed or executed here.
- Classical extended Golay code and Turyn construction: https://errorcorrectionzoo.org/c/extended_golay ; G. Nebe, *A generalisation of Turyn’s construction of self-dual codes*, 2011, https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/Turyn.pdf (bibliographic context; no claim to have independently reviewed all of its proofs).
- Earlier checkpoints 01–06 for the separate classical Monster reconstruction. The present result is on gluing the registered local codes and not on a new global Monster representation.

After extracting the archive, run with Python 3.10 or newer:

```
python monster_gluing_experiment.py > monster_gluing_results_rerun.json
```

Compare the output to `monster_gluing_results.json`. The executable needs only `monster_selection_results.json` from the previous checkpoint. The archive manifest lists the unchanged historical entries and the new files. All numerical results referenced above are directly present in the JSON or evaluated by the displayed exact formulas.
