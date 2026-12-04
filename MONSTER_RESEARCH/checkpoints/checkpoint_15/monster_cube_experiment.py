"""Exact finite experiment: cube flags, complementary Hamming codes, and Leech shell.

Python 3.10+, standard library only. Run:
    python monster_cube_experiment.py > monster_cube_results.json

The octagon-to-cube labeling is a model choice. Turyn's code construction and
Leech lattice congruences are classical. This is not a Monster-group proof.
"""
from itertools import permutations, product, combinations
from collections import Counter
from math import comb
import json

V = tuple(range(8))  # cube vertex v = (bit_0(v), bit_1(v), bit_2(v))
AXES = (0, 1, 2)
ALL = 255


def bit(x, j):
    return (x >> j) & 1


def support_mask(vertices):
    return sum(1 << v for v in set(vertices))


def span(generators):
    words = {0}
    for g in generators:
        words |= {w ^ g for w in words}
    return frozenset(words)


def permute_word(w, p):
    out = 0
    while w:
        b = w & -w
        out |= 1 << p[b.bit_length() - 1]
        w ^= b
    return out


def permute_code(code, p):
    return frozenset(permute_word(w, p) for w in code)


def parity(p):
    return sum(p[i] > p[j] for i in range(len(p))
               for j in range(i + 1, len(p))) % 2


def weight_distribution(code):
    return dict(sorted(Counter(w.bit_count() for w in code).items()))


# One Hamming code C: all affine Boolean functions on the eight cube vertices.
C_basis = [ALL] + [support_mask(v for v in V if bit(v, j)) for j in AXES]
C = span(C_basis)
assert weight_distribution(C) == {0: 1, 4: 14, 8: 1}

# A geometry-first construction of the second Hamming code D.
# Each diagonal connects v and v XOR 7. Take v of even bit parity, a star
# around v, and two of the three 3-edge paths of a given handedness.
# The signed determinant of the three ordered edge displacements is invariant
# under reversing a path, and changes sign under a spatial reflection.

def star(v):
    return support_mask(u for u in V if (u ^ v).bit_count() <= 1)


def path_mask(v, axes):
    vs = [v]
    for j in axes:
        vs.append(vs[-1] ^ (1 << j))
    return support_mask(vs)


def path_handedness(v, axes):
    # Steps have signs (-1)^{v_j} in the three permuted coordinate axes.
    return (-1) ** (parity(axes) + v.bit_count())


branches = []
for v in V:
    if v.bit_count() % 2:
        continue
    for handedness in (1, -1):
        paths = [path_mask(v, p) for p in permutations(AXES)
                 if path_handedness(v, p) == handedness]
        assert len(paths) == 3 and paths[0] ^ paths[1] ^ paths[2] == ALL
        D_basis = [ALL, star(v), paths[0], paths[1]]
        D = span(D_basis)
        assert weight_distribution(D) == {0: 1, 4: 14, 8: 1}
        assert D & C == {0, ALL}
        assert {u for u in V if star(u) in D} == {v, v ^ 7}
        branches.append((v, handedness, paths, D_basis, D))
assert len({D for _, _, _, _, D in branches}) == 8

# Exhaust every relabeling of C; compare against the geometry-first list.
all_hamming = {permute_code(C, p) for p in permutations(V)}
compatible = {d for d in all_hamming if d & C == {0, ALL}}
assert len(all_hamming) == 30 and len(compatible) == 8
assert compatible == {D for _, _, _, _, D in branches}

# Turyn's classical construction. Blocks are the three opposing-face pairs;
# each coordinate (j,v) denotes the incident face of axis j at vertex v.

def pack(a, b, c):
    return a | (b << 8) | (c << 16)


def turyn(D):
    return frozenset(pack(a ^ c, b ^ c, a ^ b ^ c)
                     for a in C for b in C for c in D)


def turyn_basis(D_basis):
    return ([pack(a, 0, a) for a in C_basis]
            + [pack(0, b, b) for b in C_basis]
            + [pack(c, c, c) for c in D_basis])


# Cube isometries, and their permutations of the 24 face-vertex incidences.
isometries = []
for p in permutations(AXES):
    for m in V:
        orientation = (-1) ** (parity(p) + m.bit_count())
        pv = tuple(sum(bit(v, j) << p[j] for j in AXES) ^ m for v in V)
        pf = tuple(8 * p[j] + pv[v] for j in AXES for v in V)
        isometries.append((orientation, pv, pf))
rotations = [(pv, pf) for orientation, pv, pf in isometries if orientation == 1]
assert len(isometries) == 48 and len(rotations) == 24
assert len({pf for _, _, pf in isometries}) == 48


def permutation_order(p):
    identity = tuple(range(len(p)))
    q = identity
    k = 0
    while True:
        k += 1
        q = tuple(p[i] for i in q)
        if q == identity:
            return k


# The octagons' directions are 120*j + 45*k degrees. Use a chosen Gray cycle
# to associate octagon vertex k with a cube vertex; consecutive entries share
# a cube edge. This is a labeling, not an isometry of the octagon and cube.
gray = tuple(k ^ (k >> 1) for k in V)
assert all((gray[k] ^ gray[(k + 1) % 8]).bit_count() == 1 for k in V)
angular = {(8*j + 3*k) % 24: 8*j + gray[k] for j in AXES for k in V}
assert len(angular) == 24 and set(angular) == set(range(24))
inverse_angular = {v: k for k, v in angular.items()}


def angular_shift(steps):
    return tuple(angular[(inverse_angular[i] + steps) % 24] for i in range(24))


parity_dodecad = support_mask(8*j + v for j in AXES for v in V if v.bit_count() % 2)
assert parity_dodecad.bit_count() == 12

records = []
for v, handedness, paths, D_basis, D in branches:
    G = turyn(D)
    G_basis = turyn_basis(D_basis)
    assert len(G_basis) == 12 and span(G_basis) == G and len(G) == 4096
    assert weight_distribution(G) == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    assert all(w.bit_count() % 4 == 0 for w in G)
    # Orthogonality to a basis plus dimension 12 proves self-duality.
    assert all((w & u).bit_count() % 2 == 0 for w in G for u in G_basis)
    assert {((w & ALL) ^ ((w >> 8) & ALL) ^ ((w >> 16) & ALL)) for w in G} == D
    assert all((ALL << (8*j)) in G for j in AXES)

    preserved = []
    for pv, pf in rotations:
        d_ok = permute_code(D, pv) == D
        g_ok = all(permute_word(w, pf) in G for w in G)
        assert d_ok == g_ok
        if g_ok:
            preserved.append(permutation_order(pf))
    assert Counter(preserved) == {1: 1, 2: 3, 3: 2}

    # Geometry's full group acts on the eight completions. It permutes the
    # chosen body diagonals; proper rotations preserve path handedness.
    for orientation, pv, pf in isometries:
        v2 = pv[v]
        if v2.bit_count() % 2:
            v2 ^= 7
        target = next(d for u, h, _, _, d in branches
                      if u == v2 and h == orientation * handedness)
        assert permute_code(D, pv) == target

    balanced = sum(w.bit_count() == 12 and
                   all(((w >> (8*j)) & ALL).bit_count() == 4 for j in AXES)
                   for w in G)
    assert balanced == 1232 and parity_dodecad not in G
    shifts = {str(15*s): all(permute_word(w, angular_shift(s)) in G for w in G)
              for s in range(24)}
    assert {int(angle) for angle, ok in shifts.items() if ok} == {0, 120, 240}
    records.append(dict(diagonal=[v, v ^ 7], handedness=handedness,
                        path_masks=paths, D_basis=D_basis, D_words=sorted(D),
                        preserved_cube_rotations=len(preserved),
                        rotation_orders=dict(sorted(Counter(preserved).items())),
                        dodecads_444=balanced,
                        parity_dodecad_is_codeword=False,
                        angular_shifts_preserved_degrees=[0, 120, 240]))

# Negative control: gluing the same Hamming code to itself permits weight 4.
control = turyn(C)
assert weight_distribution(control)[4] == 42

# Exact minimal vectors of the classical Leech lattice using one branch.
# The lattice congruences and rootlessness are explained in the research note.
G = turyn(branches[0][-1])
octads = [w for w in G if w.bit_count() == 8]


def leech_member(x):
    m = x[0] & 1
    return (all((v & 1) == m for v in x)
            and sum(x) % 8 == 4*m
            and sum((((v - m)//2) & 1) << i for i, v in enumerate(x)) in G)


shell = set()
family_counts = []
for i, j in combinations(range(24), 2):
    for a, b in product((-4, 4), repeat=2):
        x = [0]*24
        x[i], x[j] = a, b
        shell.add(tuple(x))
family_counts.append(len(shell))
for mask in octads:
    indices = [i for i in range(24) if bit(mask, i)]
    for signs in range(256):
        if signs.bit_count() % 2:
            continue
        x = [0]*24
        for k, i in enumerate(indices):
            x[i] = -2 if bit(signs, k) else 2
        shell.add(tuple(x))
family_counts.append(len(shell) - sum(family_counts))
for w in G:
    base = tuple(-1 if bit(w, k) else 1 for k in range(24))
    for i in range(24):
        x = list(base)
        x[i] *= -3
        shell.add(tuple(x))
family_counts.append(len(shell) - sum(family_counts))
assert family_counts == [1104, 97152, 98304]
assert all(sum(v*v for v in x) == 32 and leech_member(x)
           and tuple(-v for v in x) in shell for x in shell)

result = dict(
    number_of_Hamming_relabelings=len(all_hamming),
    compatible_completions=len(compatible),
    cube_geometry_matches_all_completions=True,
    proper_rotation_orbits=[4, 4],
    full_isometry_orbit=8,
    golay_weight_distribution=weight_distribution(G),
    control_D_equals_C_weight_distribution=weight_distribution(control),
    branches=records,
    leech_shell_families=family_counts,
    leech_shell_size=len(shell),
    leech_antipodal_pairs=len(shell)//2,
    symmetric_tensor_dim=comb(25, 2),
    Griess_dimension_count=comb(25, 2) + len(shell)//2 + 24*len(G),
    scope=('Exact finite enumeration. The Turyn family and classical Leech '
           'congruences are additional assumptions; octagon-to-cube labeling '
           'is chosen. No Monster multiplication or group identification is proved.')
)
print(json.dumps(result, indent=2))
