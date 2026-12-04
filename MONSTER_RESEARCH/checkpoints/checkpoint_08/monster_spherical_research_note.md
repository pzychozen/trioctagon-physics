# Spherical closure, triadic chirality and the Parker loop

**Exploratory continuation, 3 December 2026.** This note extends `monster_cube_research_note.md`. It records a specific exact model motivated by the supplied Paint drawing, not a uniquely inferred reconstruction of all of its circles. It leaves the existing TriOctagon repository and native mathematical model unchanged. The spherical arrangement, correspondence and checks below are a candidate research construction; no literature-priority claim is made. The Golay and Parker constructions are classical. The Monster's existence, its Griess product, and the physical universe are not derived by this note.

## 1. Exact spherical interpretation of the orange motif

Let \(S^2=\{x\in\mathbb R^3: \|x\|=1\}\). Write \(e_i\) for the three Cartesian unit vectors. Select the six signed directions \(F=\{\pm e_0,\pm e_1,\pm e_2\}\). For each \(f\in F\), define a closed cap and its circular boundary:

\[
K_f=\{x\in S^2:f\cdot x\ge h\},\qquad L_f=\{x\in S^2:f\cdot x=h\}.
\]

All six caps have the same angular radius \(\alpha=\arccos h\). This is a chosen cube-symmetric family of small circles, not the gnomonic great-circle grid of the classical cubed sphere. The signed directions are taken from the six cube faces, rather than fitted to the sketch.

If three pairwise neighbouring cap boundaries meet, their independent signed coordinates must all equal \(h\). The unit sphere equation then forces \(3h^2=1\). Thus the positive closure threshold in this family is

\[
h=1/\sqrt3,\qquad \alpha=\arccos(1/\sqrt3)\approx54.7356103^\circ.
\]

For \(h>1/\sqrt3\) the caps leave a gap at each of the eight diagonal directions. For \(h<1/\sqrt3\) three caps overlap with positive area there. At equality the closed caps cover the sphere (at least one absolute coordinate of a unit vector is at least \(1/\sqrt3\)), and no point has three strict cap memberships. There are exactly eight triple-boundary vertices \((\pm1,\pm1,\pm1)/\sqrt3\). Opposite caps do not intersect. Every pair of caps along different axes intersects in a two-cap spherical lens whose two endpoints are triple vertices. In the relative interior of each such lens, the third coordinate has absolute value less than \(h\). These lenses have nonempty interior, since the unit vector halfway between the two cap centres has coordinates \(1/\sqrt2>h\) along both signed axes. They are connected and disk-like, as intersections of geodesically convex caps with angular radii below 90°.

Define an orange region to be a single-cap interior: \(U_f=\{f\cdot x>h, |x_j|<h\text{ for both transverse coordinates}\}\). This is connected: the two transverse coordinates range independently over \((-h,h)^2\), and the remaining coordinate is the signed square root of \(1-x_j^2-x_k^2\). Its four sides are circular arcs of neighbouring cap boundaries. This gives six congruent orange regions, one for each signed face direction. Every circle has four vertices and four intervening open arcs. For example on \(x_0=h\), \(x_1^2+x_2^2=2/3\), and the four vertices have \(x_1,x_2=\pm h\). The relative interior of each arc belongs to exactly one other cap, so every arc separates a single-cap region from a lens. The incidence census is

| Object | Count |
|---|---:|
| Global small circles | 6 |
| Circles relevant to one cap and its four overlapping neighbours | 5 |
| Single-cap regions | 6 |
| Two-cap lenses | 12 |
| Triple-boundary vertices | 8 |
| Circular boundary arcs | 24 |
| Faces of the circle arrangement | 18 |

The multigraph is the cube edge graph with two distinct circular arcs per cube edge. Each vertex has degree six. Euler's relation is \(8-24+18=2\). The construction explains five **local** circles, not five total on the sphere. If the intended specification is exactly five global circles, it needs a different model. Indeed, a set of exactly five distinct nondegenerate spherical circles cannot be invariant under the full proper cube rotation group: a small circle has a uniquely oriented plane normal and its stabilizer has order at most four, hence an orbit of size at least six. A great circle has an unoriented normal with stabilizer of order at most eight, hence orbit size at least three. Orbit sizes divide 24, and the only allowed sizes below six are three or four; no union can have size five.

### Local planar image

In the stereographic chart \((u,v)=(x_0,x_1)/(1+x_2)\), centred at the positive \(e_2\) direction, the central cap circle has radius

\[
R_0=\sqrt{\frac{1-h}{1+h}},
\]

and the four adjacent circles have centres \((\pm1/h,0),(0,\pm1/h)\) and radius \(R_1=\sqrt{1/h^2-1}\). The four central corners have coordinates \((\pm1,\pm1)/(\sqrt3+1)\). They lie on the central circle and define an inscribed square; adding its four intermediate directions gives a regular reference octagon in this chart. The maximal centred disk inside the orange region has radius \(\sqrt{(1-\sqrt{2/3})/(1+\sqrt{2/3})}\). These formulas explain the concave sides and the inner circle in this candidate. The opposite cap's circle lies outside the central chart region. Neither the local lens nor these cap parameters are asserted to be the ordinary equal-radius planar vesica with centre separation equal to radius. The classical vesica's 60° triangle was used in the previous research note, not imposed here.

![Exact geometric candidate](monster_spherical_geometry.png)

## 2. A geometric realization of the 24 labels

Label the eight vertices by \(b\in\mathbb F_2^3\), with \(p_b=( (-1)^{b_0},(-1)^{b_1},(-1)^{b_2})/\sqrt3\). Every face-vertex flag is specified by \((i,b)\) where \(i\) is an axis and the corresponding signed face is selected by the bit \(b_i\). There are \(3\times8=24\) flags.

Traverse each orange patch boundary in the direction induced by the outward sphere orientation. Associate a flag with the outgoing arc at its vertex on that patch boundary. This gives a bijection between the 24 flags and the 24 small-circle arcs. It is equivariant under all 24 proper cube rotations; an improper rotation reverses the boundary orientation and does not preserve the outgoing convention without correction. The Python experiment verifies all 48 signed-permutation actions on the unoriented arc arrangement, and all 24 proper actions on all 24 flag-to-arc registrations.

There are three blocks of eight arcs (grouped by the unsigned axis of the orange patch owner). Splitting by the parity of the associated vertex gives two opposite tetrahedral classes of twelve flags each. These are precisely the two partitions introduced in the previous note, now realized by the geometry of the sphere.

\[
24=3\times8=12+12,\qquad \dim\mathrm{Sym}^2(\mathbb R^{24})=78+144+78=300.
\]

The 24-dimensional space is a formal coordinate space indexed by arcs, not the ambient Euclidean span of 24 points on a sphere. In particular a real-valued function with 24 independent arc labels is a chosen representation.

**Metric distinction.** Each arc midpoint has the form \(h f+\sqrt{2/3}\,g\), where \(f,g\) are adjacent signed directions. The 24 midpoints themselves split into eight per coordinate plane. These are three planar eight-point sets, but their consecutive central angles alternate approximately 19.4712° and 70.5288°: they are NOT three regular octagons. The regular octagon in the stereographic face chart is a separate reference polygon. This is a negative result against identifying the new structure directly with the native regular octagons.

## 3. Exact triadic chirality at the eight vertices

For a vertex \(p=p_b\), let \(f_i=(-1)^{b_i}e_i\) be its three incident cap directions. The unit inward tangent normals to the three circle boundaries at \(p\) are

\[
u_i=\frac{f_i-hp}{\sqrt{1-h^2}}.
\]

Their sum is zero, and for \(i\ne j\),

\[
u_i\cdot u_j=\frac{-h^2}{1-h^2}=-\tfrac12.
\]

Hence three tangent vectors meet at exactly 120°, with cyclic signed areas

\[
A_{ij}=p\cdot(u_i\times u_j),\qquad
(A_{12},A_{20},A_{01})=\frac{\sqrt3}{2}(-1)^{b_0+b_1+b_2}(1,1,1).
\]

The formula follows either by expanding the cross product (terms containing \(p\) vanish after contraction with \(p\)), or by oriented area in a common tangent frame. It gives four vertices of each sign, on the opposing tetrahedra. For an axis order \(\pi\), the sign of \(A_{\pi(0),\pi(1)}\) is \((-1)^{|b|}\operatorname{sgn}\pi\). Reversing the path reverses both factors and leaves the sign unchanged. This matches the exact path-label sign used in the first experiment, with the bit-to-vertex convention fixed above. The formula for path displacement vectors in an ambient binary cube has its own orientation convention; the matching here is a statement about the chosen labels.

**Connection to existing TriOctagon mathematics.** Paper B §§3, 6–7 defines three transported signed areas and their cyclic triple \(Z=\operatorname{Re}\Omega\times\operatorname{Im}\Omega\), carefully distinguishing a channel pseudovector from an ambient axial vector. Choose any common oriented orthonormal tangent frame at this vertex, and let \(\Omega_i\) be the two components of \(u_i\) represented as a complex number. Paper B's area formula applied to these components gives the same \(Z=(A_{12},A_{20},A_{01})\). This is a precise algebraic use of the existing readout under a new, declared encoding. No identification of this sphere with the native folded shell, and no claim of native recurrence selecting such states, is made. The three-state cyclic permutation acts on the three paths in each handed class. The existing signed area now supplies a geometric test for the earlier complementary-code construction.

## 4. Complementary codes and gluing

On the eight vertices let \(C\) be the extended Hamming code of affine Boolean functions (constant plus the three coordinate bits). Choose a body diagonal and one handedness. Let \(D\) be generated by the all-one word, the star of a chosen endpoint (itself plus its three neighbours), and two of the three shortest-path supports selected by the oriented tangent-area sign. As in the prior note, the three path masks XOR to the all-one word; choosing the other endpoint gives the same code. Enumerating all 8! coordinate relabelings of \(C\) yields 30 distinct Hamming codes. Precisely eight have intersection with \(C\) consisting only of the constant words. The eight spherical-chirality branches recover precisely those eight codes. All eight codes have dimension four, are doubly even, and have minimum weight four.

Use the classical Turyn gluing rule, with binary addition,

\[
G=\{(a+c,b+c,a+b+c):a,b\in C,\ c\in D\}.
\]

All eight branches again yield the extended Golay code parameters \([24,12,8]\), weight distribution \(1+759z^8+2576z^{12}+759z^{16}+z^{24}\), and self-duality, verified against twelve actual independent generating words. The Turyn rule and binary linear span are additional mathematical assumptions, not consequences of spherical incidence alone.

**Negative control:** all 48 cube isometries preserve \(C\) on the vertex labels. No simple cube rotation or reflection sends \(C\) to a complementary \(D\). The selected stars, paths and binary span add structure. There is no demonstrated mechanism in the native continuous TriOctagon recurrence that produces the XOR gluing or selects a unique branch. The eight possible branches deliberately remain unresolved.

## 5. Beyond counting: actual multiplication in the Parker loop

The Golay code supports a classical nonassociative Moufang loop of 8192 elements, the Parker loop. This is a genuine ingredient of classical Monster constructions (Seysen 2024, §3.2). The following constructs its multiplication for the new arc labeling; it does not construct the Griess algebra.

For codewords \(u,v,w\in G\), the three forms controlling the product are

\[
q(u)=|u|/4\pmod2,\quad b(u,v)=|u\cap v|/2\pmod2,\quad a(u,v,w)=|u\cap v\cap w|\pmod2.
\]

These are counts of selected arcs and their shared membership, not continuous signed areas. A coordinate permutation preserves these counts; their parity must not be identified with the reflection-sensitive real-valued chirality in §3. The chirality selects a code branch; the code supports determine these forms.

For the diagonal \(0\leftrightarrow7\), negative-handed branch, choose the 12-generator basis \(g_i\) from §4 in the ordering in the accompanying script. Define coefficients \(q_i=q(g_i), b_{ij}=b(g_i,g_j), a_{ijk}=a(g_i,g_j,g_k)\). Let \(x,y\in\mathbb F_2^{12}\) be code-basis coordinates. One possible factor set is

\[
\begin{aligned}
\theta(x,y)={}&\sum_i q_i x_i y_i+\sum_{i<j} b_{ij}x_i y_j\\
 &+\sum_{i<j<k}a_{ijk}(x_ix_jy_k+x_ix_ky_j+x_jx_ky_i).
\end{aligned}
\]

All operations in this equation are modulo two. Define \((x,s)\cdot(y,t)=(x+y,s+t+\theta(x,y))\). Normalization follows by setting either argument to zero. The diagonal, symmetrization and coboundary of \(\theta\) are respectively \(q\), \(b\) and \(a\). To see this, expand the integer weight of an XOR of codewords using inclusion-exclusion: after division by four and reduction modulo two, only the first three intersection orders survive. Its first polarization gives \(b\), and its third polarization gives the symmetric alternating trilinear form \(a\). Directly expanding the coboundary of each of the three cubic terms in \(\theta\) gives the six permutations of the three distinct basis indices, so it is trilinear and equals the triple-intersection form on all inputs once it agrees on basis triples. These are the classical code-loop identities. A normalized factor set of this type gives a Moufang loop; the explicit formula is a basis-dependent convention and is not asserted unique. The script also checks the Moufang identity on reproducible full triples.

### A small geometric witness of nonassociativity

Let \(a_0\) and \(a_1\) be the first and second coordinate-bit supports of the cube, respectively. Choose the negative-handed path \(c=\{0,1,5,7\}\). Consider three codewords

\[
X=(a_0,0,a_0),\quad Y=(0,a_1,a_1),\quad Z=(c,c,c).
\]

Their weights are 8, 8 and 12. The common intersection lies entirely in the third axis block and contains exactly the arc labeled by vertex 7 (zero-based packed coordinate 23). This produces the exact loop relation

\[
(XY)Z=-X(YZ),
\]

where \(X,Y,Z\) now denote positive lifts into the loop. Both products have codeword 12939017 in the script's packed representation; their sign bits are 0 and 1. This is a concrete instance of a nontrivial associator expressed in the new geometric labels, not a numerical match to a group dimension.

### Executed checks

- 24 boundary arcs, 12 distinct undirected cube edges (two arcs per edge), six arcs at each of eight vertices, four arcs for each of six circle boundaries and orange regions.
- 1,152 circle/arc action checks (48 isometries × 24 arcs); 576 orientation-preserving flag-action checks (24 × 24).
- Exact symbolic tangent identities and 48 oriented-pair area checks; 48 path-reversal checks.
- All 30 Hamming relabelings and all eight complementary codes recovered; all eight Golay branches constructed and checked.
- For the selected loop: all 4,096 square identities and all 16,777,216 ordered commutator pairs checked; all 1,728 ordered basis-associator triples checked (basis suffices for the trilinear identity by the polynomial proof). A fixed seed additionally exercises 20,000 arbitrary associator and Moufang triples each; these are samples, not exhaustive triple enumeration.
- The associator radical is exactly the zero and all-one codewords, checked against every basis pair for all 4,096 words; these two also commute with every word. The resulting loop centre has four elements.

The previous note already constructs the minimal Leech shell and reproduces the known dimensional inputs 300, 98,280, 98,304. This continuation goes one step beyond those counts by implementing a nontrivial classical product. The Griess multiplication, the Conway order-three extension, and an independent explanation of the Monster's necessity remain open. In particular the cube rotations are not the Monster, nor is the loop the Monster group.

## 6. Infinite planar continuation and a limitation of the 3D lift

A planar candidate has equal disks centred at \(d\mathbb Z^2\), with \(r=d/\sqrt2\). At this radius the square grid has no uncovered region, cardinal neighbours overlap, and diagonal neighbours merely touch. The four closest circles meet at each square-grid corner. A single-covered region has four concave circular sides, and the maximal centred inner disk has radius \(d-r\). Repeating this translation pattern makes an arbitrarily large 2D map. The experiment verifies the adjacency census on a 5×5 periodic grid. The coverage and tangency statements follow analytically from the distance to the closest lattice centre.

The flat pattern has fourfold vertices, while the spherical pattern has threefold vertices. One cannot retain all local incidences and the Euclidean metric of an infinite plane while closing it onto a finite sphere. The six spherical patches and eight corner defects are meaningful features of this particular lift, not evidence for a physical universal network. A classical related approach, distinct in metric details, is the cubed-sphere grid of Ronchi, Iacono and Paolucci (1996).

A simple 3D cubic-lattice extension is also constrained. Equal balls centred at \(d\mathbb Z^3\) cover space only when \(r\ge\sqrt3d/2\) (the cubic cell centre is the farthest point from its nearest site). To prevent positive-volume overlaps between face-diagonal pairs one needs \(r\le d/\sqrt2\). These conditions are incompatible. Thus the straightforward equal-ball lift cannot simultaneously cover space and retain only cardinal-neighbour overlaps. Other 3D constructions can be investigated without assuming this particular lift is universal.

## 7. Research disposition and next target

The exact new connection is the local 120° signed-area triple, providing the chirality test used to recover complementary codes on a geometric 24-arc carrier. The next substantive question is whether a native operator or its controlled extension can select the discrete path-support rule and its binary closure rather than taking those as modelling inputs. After that, the classical Griess algebra and order-three extension must be studied at the level of product preservation and representations, not merely dimensional agreement. No change to the native code or paper is requested or performed here.

## Sources and reproduction

- TriOctagon Paper B v0.1.2, §§3, 6–7: https://github.com/pzychozen/trioctagon-physics/blob/main/papers/PAPER_B/publication/v0.1.2/PAPER_B_TRIADIC_CHIRALITY_AND_ORIENTATION_GEOMETRY_PUBLICATION_v0.1.2.md (retrieved blob `5ea5d3fdd040673778ef9dc1a61f228388434e1f`).
- TriOctagon Paper C v1.0.1: https://github.com/pzychozen/trioctagon-physics/blob/main/papers/PAPER_C/publication/v1.0.1/PAPER_C_EXACT_TRIOCTAGON_GEOMETRY_PUBLICATION_v1.0.1.md . The native folded shell has different geometry and topology.
- Historical containment analysis TL3: https://github.com/pzychozen/trioctagon-physics/blob/main/papers/MEASUREMENT_AND_CHIRAL_DRIFT/v0.1.1/measurement/supplement/historical/TL3_vesica_containment_20261006/TL3_VESICA_3D_CONTAINMENT_SHELL.md (blob `1ea78b3986523db727a4f18ad2562cd88982de9f`); no unique sphere lift was selected there.
- Turyn construction: https://cseweb.ucsd.edu/classes/fa21/ece259-a/Lectures/lecture09-handout.pdf ; https://www.math.rwth-aachen.de/~Gabriele.Nebe/talks/OW.pdf .
- M. Seysen, *A fast implementation of the Monster group: The Monster has been tamed*, Journal of Computational Algebra 9 (2024), 100012, §§3.2, 5: https://doi.org/10.1016/j.jaca.2024.100012 .
- S. Morier-Genoud and V. Ovsienko, *A series of algebras generalizing the octonions and Hurwitz–Radon identity*, code-loop section: https://sophie-moriergenoud.perso.math.cnrs.fr/Publi/OctoCliffCMP.pdf .
- C. Ronchi, R. Iacono and P. S. Paolucci, *The Cubed Sphere*, Journal of Computational Physics 124 (1996), 93–114: https://doi.org/10.1006/jcph.1996.0047 .

Run from the folder containing the attached script:

```sh
python monster_spherical_experiment.py > monster_spherical_results.json
python monster_spherical_figure.py
```

The first script needs Python 3.10+ and SymPy; the second needs NumPy and Matplotlib. The JSON records the exact discrete tests and explicitly labels the midpoint angle estimates as approximate. The plotted fills are sampled raster illustrations, not the evidence of exactness. The original sketch's additional circles, precise ratios, and possible five-global-circle interpretation have not been fitted or resolved.
