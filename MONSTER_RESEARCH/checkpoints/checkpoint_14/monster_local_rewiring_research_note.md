# Monster research — checkpoint 13
## Exact local reconnection, complete boundary equivalence, and noncommuting state lifts

Continuation of CP12, 4 December 2026. Exact finite-field mathematics; no native dynamics run, repository edit, or new Monster automorphism construction.

**Main results.** The one-bit ambiguity in the CP12 boundary descriptor disappears: double evenness of the local codes fixes that bit from the boundary slopes. For a fixed handedness field, the complete boundary-code equivalence class has exactly `4^((a−1)(b−1)(c−1))` diagonal fields. These equivalence classes admit an explicit, reversible, eight-cell local update that preserves every actual external port word, not just the dimension or space of possible words. Its induced map preserves the cubic code-loop forms. A signed boundary-weight formula explains this more generally for bipartite networks of doubly-even codes. The diagonal updates commute, but their lifts to actual internal states need not; overlapping patches can leave a compact constant-edge cycle after a closed sequence of reconnections. There is a no-go for making all these lifts commute using fixed patch-supported linear constant routing. All these results refer to the CP12 adopted star-port model, not to a recovered continuous physical motion law.

## 1. Inputs and conventions

Use CP12 §5–6, with the same coordinate order `(j,v)` (label `8j+v`), two chiral registrations `G_h`, and the active three-exchange permutation `σ_d`, `h∈{+1,−1}`, `d∈{0,1,2,3}`. The local code on physical slots is `σ_d G_h`. Opposed ports match in the fixed four-bit ordering. Six local ports have common parity `p`, and connectedness makes p common across the box. For a port use

    f(u,v)=c+r u+s v+p uv,   (u,v)∈F2².

Here c is its constant bit, (r,s) its two slope bits. The code is binary, linear, self-dual, doubly even and dimension twelve. Every common-parity input on three ports has four completions; outgoing slopes and the sum of six port constants are unique given those inputs. CP12 establishes this, and the new executable independently reconstructs the eight local codes from all geometric star/path masks, recovers both original CP07 Golay hashes, and enumerates all 32,768 switched words. The full local transfer table agrees exactly with CP12, including the four completions per input and the common CP08 even transfer. No original code or file is changed.

Use the CP08 common normalized slope frames from the two balanced vectors (30,43), with GF(4) represented by 0,1,2,3, where 2=ω, 3=ω², and `ω²+ω+1=0`. To avoid a collision with the port slope letter s, write the scalar source as `z(c)` at cell c. For each h let `ρ_h(d)` be the scalar obtained by subtracting (XOR) the CP12 odd offset for d=0 from that for d and identifying the result with the balanced plane. Its exact table is:

| h | d=0 | d=1 | d=2 | d=3 |
|---|---|---|---|---|
| + | 0 | 1 | 3 | 2 |
| − | 0 | 3 | 2 | 1 |

Then `z(c)=ρ_h(d(c))` is a bijective four-valued state label for the diagonal registration. In these normalized frames the input-output equation is

    y = T_h x + p (b0 + z·1),
    T_h = I + (ω^h−1) J,
    1=(1,1,1)^T.

The normalized d=0 offset b0 is independent of d (its three entries in these frames are 2,1,3). The constant equation is `sum(six constants)=ℓ_{h,d}(x_raw)+p k_d`. Raw slope coordinates are used in that equation. Its linear functional ℓ is affine in z; the executable checks all 32 choices of h and pairs of source values.

Let the rectangular cell array be a×b×c, with `N=abc`, `S=ab+bc+ca`, `E=3N−S` internal matched ports (edges), and `K=(a−1)(b−1)(c−1)`. There are S incoming and S outgoing external ports. The total code dimension `2N+3S+1`, boundary dimension `4S`, and invisible constant-cycle dimension `2N−S+1` remain the CP12 values. These are state-space dimensions, not the dimensions of the space of diagonal assignments.

## 2. The missing bit is not independent

**Theorem 1.** For any globally admissible word of common parity p, its total exterior Hamming weight satisfies

    wt(boundary) = 2 E p   (mod 4).

Proof: summing the doubly-even local word weights counts the exterior once and every internal port twice. The parity of each internal port's weight is p. Thus `0 = wt(boundary)+2Ep (mod4)` and the minus sign is immaterial modulo four. ∎

For p=1 the four positions of a port with constant zero have weight `1+2rs`. Complementing all four bits (changing its constant) toggles its weight modulo four by two. If κ denotes the XOR of all external constants, then

    wt(boundary) = 2S + 2 sum_external(rs) + 2κ  (mod4).

Combining with Theorem 1 gives the exact formula

    κ = N + sum_external(rs)   (mod2).

For the zero-incoming-slope odd reference of CP12, the incoming summands vanish. Thus κ is determined by the outgoing odd slope offset b in the retained raw port frames. In particular **there is no additional bit to resolve inside a fixed (h,b) fiber**. This conclusion uses exact weight congruences, not an assumption that self-duality by itself implies double evenness of the exterior. In fact the exterior code is doubly even iff E is even, since p=1 states exist.

CP12 §6.2 proved that (h,b,κ) determines the complete labelled boundary code: even slopes are fixed by h, the even constant-sum functional follows from self-duality paired with an odd reference, and the odd coset follows from one odd reference modulo the even subcode. Theorem 1 removes κ from this descriptor. Conversely b is recovered from the code itself by taking odd parity and zero incoming slopes, because every such word has the same outgoing slopes. For fixed h, equality of b is therefore exactly equality of full boundary codes.

By CP12 §6.1, δz and the local common increment difference Δ are related by an invertible triangular linear change of variables (for fixed h):

    Δ(c) = (ω^h(c)−1) sum_j x_diff,j(c) + δz(c),
    x_diff,j(c) = sum_{k<c_j} Δ(c with coordinate j replaced by k).

Equality of external b is equivalent to all axial line sums of Δ vanishing. The kernel is the tensor product of the three zero-sum spaces, of GF(4) dimension K. Consequently the exact counts for each fixed h are:

    fields giving each complete boundary code = 4^K,
    distinct boundary codes = 4^(N−K).

This completes the CP12 inverse problem for d. No reconstruction of the individual d labels from this particular exterior can distinguish members of the same fiber. These are exact model counts, not estimates of physical observability. CP08's even slope inverse continues to distinguish h; it is not rerun here for arbitrary h pairs.

**Independent finite evidence:** one exhaustive 2³ census for CP12's collision sign field sweeps all 65,536 diagonal fields and obtains 16,384 distinct b values, each with exactly four fields. Every κ agrees with the formula, so the (b,κ) census is identical. We use the established descriptor theorem to infer full-code counts; we do not separately enumerate all words of 16,384 boundary codes. Full binary nullspace projections are separately compared in six selected arrays up to 4³, before and after compositions of local moves. Their canonical bases agree exactly.

## 3. A reversible local law that preserves the entire exterior

The zero-sum space on a finite line is spanned by adjacent two-point vectors `e_i+e_(i+1)` over GF(4). Products of three such vectors give a basis for the entire Δ kernel. Choose an elementary 2×2×2 patch A with lower corner o, and t∈GF(4). Set Δ=t on its eight cells, zero elsewhere. Every affected line meets A in two cells and the increment cancels at its far end. On an affected cell the incoming difference in direction j is t on the upper local layer and zero on the lower layer. Inverting the triangular equation gives the update

    z'(c)=z(c)+t                       if sum(c−o) even,
    z'(c)=z(c)+ω^h(c) t                if sum(c−o) odd,
    z'(c)=z(c)                         outside A.

Here all additions are GF(4), and `d'=ρ_h^-1(z')`. This formula is strictly local on A, depends only on the local sign and the chosen scalar t, and leaves h unchanged. For every nonzero t all eight labels change. Its source translations are linear in t and do not depend on the previous z. The three nonidentity operations on a patch form the nonzero elements of an additive Klein four group. All diagonal-field updates on different patches commute. The translated adjacent-cube modes form a basis of the kernel in Δ coordinates, so their two binary scalar directions span *all* fields with the same boundary code, not merely some collision witnesses. Thus every equivalence fiber is a torsor for an additive group of size `4^K`. Arbitrary finite compositions also make sense in the infinite cubical lattice; this is not a claim about recovery from an infinite boundary or about all noncompact fields.

### 3.1 Lifting the law to actual states

The previous argument compares code spaces. We now give a bijection on the actual globally admissible words. The construction reads only the eight cells in A and keeps all ports on its exterior fixed, so it works as a local map in a larger network.

1. Change d using the equation above.
2. For each of the twelve internal edges of A, add the affine zero-constant port word with normalized slope `p t` (on both matched ends). All other port words are left unchanged at this stage. Each port parity remains p. The incoming difference at each cell is as in the derivation, multiplied by p. The outgoing difference is the complementary layer. Substitution into the actual `T_h` equation proves that the new port slopes are legal for d'.
3. Compute the residual `r(c)` of the local constant-sum equation at each of the eight cells. Because A itself has unchanged complete boundary code by Theorem 1 and the source-mode theorem, the specified exterior word has a completion in the new model. The slope sweep from its specified incoming exterior fixes all interior slopes uniquely; these are exactly the slopes from step 2. Therefore the only remaining constraints are on internal constant bits, and `sum_A r=0`. This also proves evenness of the residual without assuming a special state parity or pattern.
4. Choose a spanning tree on A's cell-edge graph, root at its lower corner. A concrete choice used in the executable is to clear the first nonzero local coordinate in axis order 0,1,2 to obtain each vertex's parent. For each tree edge complement the four port bits at both ends iff the XOR of the residual over the child subtree is one. This solves the incidence equation `∂e=r` without touching an exterior port. The correction is unique on this tree.

The selected spanning tree is an adopted implementation convention, not a geometric selection of a preferred physical axis. The map is binary-linear on the original state space for a fixed d transition: p is a linear coordinate, the slope correction is proportional to p, and the residual is a difference of linear constant-sum functions for the two fixed registrations. Tree correction is linear in the residual. Applying the same update again restores d and all slopes. The second residual equals the first because the difference of the required local constant sums between the restored and changed slope/registration states is symmetric in F2, while the first tree correction already satisfied the target equation. Hence the same tree correction restores the constants. The law is an involutive linear isomorphism between the two state spaces, identical on exterior words. For one patch, any sequence of updates has the same effect as their GF(4) sum: the slope changes add and the residual differences telescope through the same linear tree solver.

This is not a law selecting when to update or choosing t spontaneously. The clock/order, t, and constant solver have not been derived from native continuous dynamics. The all-zero state is preserved as a binary state even when the diagonal registration changes. This differs from a pure permutation of old fixed labels or from time evolution of the original unchanged code.

## 4. The loop phase is entirely determined by a signed boundary weight

**Theorem 2 (bipartite signed-weight identity).** Consider *any* finite bipartite graph of doubly-even local binary codes with matched disjoint ports along internal edges, in the same central phase summation convention as CP08. Let B0 be the exterior weight on black cells, B1 the exterior weight on white cells, and I the sum of internal port weights counting each edge once. Then

    W0 = B0+I = 0 mod4,
    W1 = B1+I = 0 mod4.

The total local square phase is `q=(W0+W1)/4 mod2`. But `W0+W1 = (B1−B0)+2W0`; since W0 is divisible by four, the last term is divisible by eight. Therefore

    q = (B1−B0)/4 mod2.

The numerator is an integer multiple of four; the formula is unchanged modulo two if the colors are swapped. ∎

This is stronger than merely showing that q descends modulo the zero-boundary cycle states of a fixed network: it is the *same* signed-boundary function for any local doubly-even attachments on that bipartite graph sharing a labelled boundary word. The proof does not require the CP12 common parity or the special cube code. It applies also to the older CP07 normal-port model, wherever its stated double-evenness and bipartite matching apply. It need not hold on nonbipartite graphs; no claim of an analogous invariant there is made here.

By the standard polarization of the binary cubic form, the commutator and associator are `b(x,y)=q(x+y)+q(x)+q(y)` and `a=Δ³q`. Equivalently they are the sum of local pair intersections divided by two mod2 and triple intersections mod2. These are the classical code-loop square, commutator and associator forms [1,2]. The local update is linear on states and fixes their complete exterior, so it preserves all three forms exactly. In the CP08 central-sign convention, the induced boundary cubic space, and hence the corresponding code loop up to a choice of equivalent factor set, is unchanged. We are **not** claiming that a particular chosen sign section is pointwise invariant or that the 196,884-dimensional Griess multiplication is automatically preserved. A particular lift to signed loop elements is additional gauge/section information; no new such explicit signed lift is implemented here.

## 5. Diagonal updates commute, actual-state updates need not

This is a further consequence of the local lift. For the chosen spanning tree write `R_A` for the linear map that sends an even cell residual to the tree edges to complement. Denote the lift of a patch move by `U_A(t)`. Both U_A and U_B are involutions, and at the diagonal-field level they commute. Their two orders leave identical slope fields and diagonal assignments. Only constant bits may differ, and the difference must be a zero-boundary even-degree edge cycle.

We can predict that difference exactly. For p=0, slopes do not change, and ℓ is affine in z. Thus the mixed second difference of the local constant requirement vanishes. For p=1, §2 on a single cell gives the required constant sum

    κ_cell = 1 + sum_six_ports r s.

Its mixed second difference between the two moves is the sum of the symplectic pairings of their slope shifts on each incident port. The normalized slope frames are invertible binary maps in dimension two and hence preserve the alternating determinant form. For t,u∈GF(4), this pairing equals one iff both are nonzero and distinct. On an edge common to both patch interiors it is this pairing; on other edges it is zero. Consequently, for the two updates with independent t,u and odd p, the mixed residual is the incidence vector of the common internal-edge set. It is zero for p=0 or dependent t,u. Denote this residual by r_AB. The two compositions differ by the cycle

    Z_AB = R_A r_AB + R_B r_AB.

Proof: let L denote the local required constant sums as a function of the fixed source fields, slopes and common parity. A move changes them by a first difference. Performing B before A changes the residual for A by the mixed difference of L, equal to the change for B when performed after A. With fixed linear R_A and R_B the two orders therefore differ by the displayed expression. Each R is a right inverse of incidence on the even residual, so ∂Z_AB=0. The shifts and residuals are independent of the initially chosen constant representatives. In the nonzero case the commutator (the four-step closed sequence of involutions) produces the same cycle: fixed constant cycles pass through subsequent moves unchanged, since the local constant sums do not depend on the choice of representative. ∎

For two adjacent elementary patches, their intersection has lengths one or two along each axis. At each common cell the degree in common internal edges is the number of length-two directions. Thus r_AB vanishes if they share only a vertex or share a full face; if they share exactly one edge, r_AB is the pair of endpoints of that edge. If the patches coincide, both routing maps are the same and their difference vanishes. Disjoint patches commute as well.

The chosen tree sends the two endpoints of an edge to the unique tree path between them. For the edge-only overlaps these paths can be different. The result can be an elementary square, a six-edge cycle, or zero depending on orientation of the overlap in the chosen tree convention. The executable checks all 27 relative offsets in {−1,0,1}³, all nine nonzero scalar pairs, both parities, with deterministic random h,d and valid actual input words: 486 complete comparisons. 438 give zero difference, 24 give four-edge cycles, and 24 give six-edge cycles. These counts refer to this particular routing and chosen offset domain, not to a universal distribution of physical events. An explicit noncommuting witness includes initial h,d and all port words in the JSON. Both final states have exactly the same h,d and entire exterior, yet are different inside. The predicted and actual edge sets agree in all tests. Since ∂Z_AB=0 this is precisely the invisible constant-cycle type of CP12, not the same as the invisible source/diagonal field.

### 5.1 Restricted obstruction to eliminating every such cycle

**Theorem 3.** On the infinite cubical lattice (or at a fully surrounded elementary patch), it is impossible to choose a fixed linear constant solver R_A on each patch, supported on its internal edges and right-inverting incidence, so that every pair of these actual-state lifts commutes for all parities and scalar choices.

Proof: Fix A and any of its twelve internal edges e. There exists an elementary patch B sharing exactly that edge, obtained by shifting the two transverse coordinates one step outward. Choose p=1 and two distinct nonzero t,u. The mixed residual is ∂e. If the lifts commute, `R_A ∂e=R_B ∂e`. By the patch support restriction their common result is supported only on e; to have incidence ∂e it must equal e. Thus if every pair commutes, `R_A ∂e=e` for every one of A's twelve edges. Take the four edges of a square in A. Their incidence sum is zero, but linearity would imply `R_A(0)` equals the nonzero square edge set, a contradiction. ∎

This proves a routing obstruction *within the stated class*. It does not exclude state-dependent or nonlinear corrections, joint multi-patch solvers, enlarged registers, or nonlocal routing. It is not a statement that the physical universe has gauge curvature. It does show why a fixed local linear state realization of these commuting source changes must admit some noncommutativity. For the selected tree, the script computes ranks of the generated commutator cycles on several boxes:

| Side | Commutator span rank | Full internal cycle dimension |
|---:|---:|---:|
| 2 | 0 | 5 |
| 3 | 6 | 28 |
| 4 | 35 | 81 |
| 5 | 100 | 176 |
| 6 | 213 | 325 |
| 8 | 631 | 833 |

These are finite exact ranks for the one adopted tree; no general formula or classification of the full lift group is asserted. In particular the observed commutators alone do not generate every invisible cycle in these boxes.

## 6. Verification and reproducibility

The new pure-Python experiment is independent of the execution of CP12 (it reads the retained result tables and regenerates the local codes rather than importing the expensive earlier scripts). It uses exact bit masks, GF(4), binary elimination and deterministic random sampling; no floating-point geometric measurements. It emits a deterministic JSON with input hashes, source encodings, census, rank results, counters and explicit witness.

- 32,768 local words regenerated; all local transfer values checked; eight local tables equal CP12.
- All 65,536 d assignments in one 2³ sign field swept; the 16,384 fibers have equal size four and no extra constant-bit distinction.
- All 256 sign assignments of a 2³ box, all three nonzero scalar updates, both state parities: 1,536 actual-state move/inverse checks. Including larger-box checks, 1,559 actual moves preserve the entire boundary, local membership, internal matching and the signed cubic phase and reverse exactly.
- Eight array sizes including slabs and 8³: exact slope-map rank and exact rank of 1,020 elementary binary move vectors across these sizes. Six selected complete boundary-space projections independently compare the actual glued binary code nullspace before/after move compositions. The 8³ kernel has rank 686 in the source variables, not 686 internal constant-cycle modes.
- 192 linearity comparisons for actual lifts, 32 same-block group-law comparisons, 576 square/commutator/associator comparisons. The general proof is not inferred from these samples.
- 486 overlapping-lift order comparisons including 69,984 individual internal edge-difference checks; exact formula verified; ranks computed for six boxes and a square incidence obstruction certificate retained.

Run from the cumulative archive:

```bash
sha256sum -c SHA256SUMS_checkpoint_13.txt
python monster_local_rewiring_experiment.py
```

Compare the generated `monster_local_rewiring_results.json` to the distributed bytes. The script writes only that JSON. Prior 48 ZIP entries are preserved. Counts report finite predicates or instances, not independent theorem counts. No external Monster software comparison, independent review, or mathematical novelty claim is included.

## 7. Disposition and next research target

CP12's question about changing connectivity while conserving complete exterior behaviour is answered for the adopted model: the one remaining bit is forced, the full equivalence fibers have an explicit basis of local eight-cell moves, and these moves lift to reversible actual-state transformations preserving the entire boundary cubic structure. The order of lifts can retain information in the invisible cycle sector even when the diagonal labels themselves return to the same state. The routing obstruction explains a limit to simultaneously local, linear, commuting lifts; it is not a physical dynamics derivation.

The original question about the Monster's necessity is still open. The new law assumes a patch and a scalar t, and a chosen local routing convention; neither is selected by the original sphere drawing or native TriOctagon recurrence. No native dynamics runs, no spin/Griess lift of CP12's four nearest operators, and no repository changes. I would next **return to the Monster construction and explicitly lift the four nearest-sextet operators from CP12 to the 4,096-dimensional spin representation and the Griess algebra**, then investigate the group generated by these four and the existing geometry, rather than extending the network indefinitely. In parallel the new boundary/cycle mathematics stands as a separate exact conditional result; do not conflate its local commutator cycles with classical Monster triality or the Parker loop's associator.

## References and internal authority

[1] Petr Vojtěchovský, *Combinatorial aspects of code loops*, Commentationes Mathematicae Universitatis Carolinae 41 (2000), 429–435, https://dml.cz/handle/10338.dmlcz/119176. Abstract and bibliographic record consulted for classical code-loop existence/equivalence and symplectic cubic spaces.

[2] Gábor P. Nagy, *Direct construction of code loops*, Discrete Mathematics 308 (2008), https://doi.org/10.1016/j.disc.2007.09.056. Publisher abstract consulted for established code loops from doubly-even codes and the relationship to groups with triality. The article's full proofs were not consulted; the signed-weight and routing results in this checkpoint are derived above.

Internal sources: CP07 code hashes and fixed normal interface; CP08 §2/§5 normalized slope frames, boundary inverse and code-loop phase descent; CP12 §5–6 star-port code, affine transfer, dimensions and source rank. Retained in the cumulative archive with their original bytes. No assertion of novelty is inferred from the references.
