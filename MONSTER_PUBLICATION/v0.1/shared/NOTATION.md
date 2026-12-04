# Common notation and conventions

| Symbol / convention | Meaning and boundary |
|---|---|
| `v = v0 + 2 v1 + 4 v2` | Boolean cube vertex, 0 through 7 |
| `8j+v` | Formal incidence label, channel j=0,1,2; not a physical dimension |
| `+` on binary supports | XOR; unions/intersections are written explicitly |
| `1` / all-one word | Eight-bit mask 255 in local Hamming codes; size stated when different |
| `C_aff`, `D_{d,h}` | CP01–05 marked-diagonal affine-moving registration |
| `C_star`, `D_h`, `G_h` | CP06 onward unmarked star/path registration; handedness sign retained from the 0/1 embedding |
| `L3`, `K` in Paper I | Native integer triad matrix, then the explicitly adopted binary tensor operator; not the nonlinear dynamics |
| `omega` | F4 root of omega²+omega+1=0; serialized field values 0,1,2,3 correspond to 0,1,omega,omega² |
| normal ports | Order x−,y−,z−,x+,y+,z+; face bits f00,f10,f01,f11 with lower transverse axis varying first |
| `f=d+ru+sv+puv` | Constant, two slopes and parity; `d` here is a port constant, not a diagonal label |
| `h(n)`, `tau(n)` | Local handedness and absolute-parity sign in Paper II; neither is Griess triality |
| `N,S,E,K` in Paper II | abc, ab+bc+ca, 3N−S, (a−1)(b−1)(c−1); K counts source modes, not Paper IV's phase group |
| `U,V,W` in III/IV | Symmetric matrices, short-line sector and spin tensor; dimensions 300,98280,98304 |
| raw v / sqrt(8) | Lattice vector; short vectors have squared norm four, not one |
| metric | Frobenius on U; orthonormal V and spin; product W. U off-diagonal basis norm²=2; other basis norm²=1 |
| unit | I/4 in the real unital Griess normalization |
| `P(a,b)` | e_t ↦ (−1)^(b·t)e_(t+a); packed quotient label a+4096b; signed representative (label, sign bit) |
| composition | Column-vector operators; rightmost factor first; inverses respect the diagonal metric |
| `Q`, `H0`, `Qx` | 576 coordinate group, its selected 576·2^11 spin lift, and extraspecial group of order 2^25, respectively |
| `tau` in III/IV | Full classical Griess triality; distinct from channel cycle, slope transfer and spatial rotation |
| `x,z` in Paper III | Central involution and the noncentral x_Omega in the standard four-group |
| `z_c` in Paper IV | Central involution, called z in the historical CP17 note; avoids collision with III's z |
| `E_j`, `e_j=E_j/4` | Octad block projector and Griess idempotent |
| `A_j`, `A_0` in IV | Three 156-dimensional factors and their 468-dimensional direct sum; mathematical j=1,2,3 corresponds to serialized j=0,1,2 |
| `H_res`, `H`, `K` in IV | Restriction image, actual 35-generator full-action group, and its constructed 2^15 phase subgroup |
| `R_10`, `(x,y)` | Plus-type ten-dimensional binary quadratic space, q=x·y; distinct from Leech's 24-bit quotient |
| `S` in IV | Fifteen-dimensional gluing in a thirty-bit ambient space; not the 24-bit Golay code or spin space |
| `T` in IV | Unique binary intertwiner, output bits x1,x2,y in successive five-bit blocks; phase words are T-transpose times dual labels |
| character traces | All class-comparison traces are on degree 196883 after subtracting the unit; unital traces are stated separately |
| `:` / semidirect notation | Used for the proved restricted 2^20 splitting; never inferred for the outer 2^15 extension |

Finite comparison counts are not theorem counts. Every named sample retains its sample size. Exact rank and group-chain claims rely on the retained complete certificates and stated classical identification hypotheses. Original files are never normalized or corrected in place.
