"""Sphere/cube circular-patch construction and oriented-code checks.
Run: python monster_spherical_experiment.py > monster_spherical_results.json
Standard library + SymPy. Geometry identities use exact arithmetic. This is a
candidate interpretation of the sketch, not a fit or a native kernel change.
"""
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from math import comb
import json
import sympy as sp

V = tuple(range(8))
AX = (0, 1, 2)
ALL = 255
h = sp.sqrt(3)/3
f = tuple((i,s) for i in AX for s in (1,-1))

def sign(v,i): return 1-2*((v>>i)&1)
def vertex(v): return sp.Matrix([sign(v,i) for i in AX])
def axisvec(i,s=1): return sp.eye(3)[:,i]*s
def perm_sign(p): return (-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))
def mask(vs): return sum(1<<v for v in set(vs))
def span(gs):
    r={0}
    for g in gs: r |= {v^g for v in r}
    return frozenset(r)
def weightdist(code): return dict(sorted(Counter(w.bit_count() for w in code).items()))
def relabel(w,p): return sum(1<<p[i] for i in range(len(p)) if (w>>i)&1)

def face_vertices(face):
    i,s=face
    return tuple(v for v in V if sign(v,i)==s)

# Each arc on circle i inside adjacent cap j is a separate edge of the
# spherical arrangement. Its endpoints are the two cube vertices shared by
# those faces; j is the orange-region owner of that arc.
arcs = {(a,b):tuple(sorted(set(face_vertices(a))&set(face_vertices(b))))
        for a,b in permutations(f,2) if a[0]!=b[0]}
assert len(arcs)==24 and all(len(e)==2 for e in arcs.values())
assert all((u^v).bit_count()==1 for u,v in arcs.values())
assert len(set(arcs.values()))==12
assert set(Counter(arcs.values()).values())=={2}
assert Counter(v for e in arcs.values() for v in e)=={v:6 for v in V}
assert Counter(a for a,b in arcs)=={a:4 for a in f}
assert Counter(b for a,b in arcs)=={b:4 for b in f}

# Assign each arc to the start vertex when traversing its orange patch with
# outward orientation. This gives a proper-rotation-equivariant flag labeling.
flag_to_arc={}
for (a,b),(u,v) in arcs.items():
    normal=axisvec(*b)
    det=normal.dot(vertex(u).cross(vertex(v)))
    assert det != 0
    start=u if det>0 else v
    flag_to_arc[(b[0],start)]=(a,b)
assert len(flag_to_arc)==24 and set(flag_to_arc)==set(product(AX,V))
assert len(set(flag_to_arc.values()))==24

# Verify all exact vertices and the arc-midpoint metric. Every arc midpoint
# has owner coordinate sqrt(2/3), circle coordinate 1/sqrt(3), third zero.
arc_midpoints=set()
for (a,b),(u,v) in arcs.items():
    p,q=vertex(u)*h,vertex(v)*h
    for z in (p,q):
        assert sp.simplify(z.dot(z))==1
        assert sp.simplify(axisvec(*a).dot(z)-h)==0
        assert sp.simplify(axisvec(*b).dot(z)-h)==0
    m=h*axisvec(*a)+sp.sqrt(6)/3*axisvec(*b)
    assert sp.simplify(m.dot(m))==1
    assert sp.simplify(axisvec(*a).dot(m)-h)==0
    assert sp.simplify(axisvec(*b).dot(m)-sp.sqrt(6)/3)==0
    arc_midpoints.add(tuple(m))
assert len(arc_midpoints)==24
assert Counter(tuple(i for i,x in enumerate(m) if x!=0) for m in arc_midpoints)=={(0,1):8,(0,2):8,(1,2):8}

# Three inward, unit tangent normals at each triple intersection.
# Compute oriented area in the common tangent plane, using the same formula
# as Paper B's transported pair areas. These vectors are newly constructed,
# not native folded-panel positions or a new dynamical state law.
chirality={}
for v in V:
    p=h*vertex(v)
    n=[sp.simplify((axisvec(i,sign(v,i))-h*p)/sp.sqrt(1-h*h)) for i in AX]
    assert sp.simplify(sum(n,sp.zeros(3,1)))==sp.zeros(3,1)
    assert all(sp.simplify(n[i].dot(p))==0 for i in AX)
    assert all(sp.simplify(n[i].dot(n[j]))==(1 if i==j else -sp.Rational(1,2)) for i,j in product(AX,repeat=2))
    for pi in permutations(AX):
        val=sp.simplify(p.dot(n[pi[0]].cross(n[pi[1]])))
        expected=(-1)**v.bit_count()*perm_sign(pi)
        assert sp.simplify(val-expected*sp.sqrt(3)/2)==0
        chirality[v,pi]=expected

# Reversing a path reverses both the vertex sign and the ordered axis parity.
assert all(chirality[v,pi]==chirality[v^7,pi[::-1]] for v in V for pi in permutations(AX))

# All proper cube rotations preserve the complete circle/arc structure and
# the oriented incidence labeling. Improper maps reverse boundary orientation.
rot_checks=0
full_checks=0
for pi in permutations(AX):
    for flips in V:
        orient=perm_sign(pi)*(-1)**flips.bit_count()
        def vf(v): return sum((((v>>i)&1)^((flips>>pi[i])&1))<<pi[i] for i in AX)
        def ff(face):
            i,s=face
            return pi[i],s*sign(flips,pi[i])
        for (a,b),end in arcs.items():
            assert tuple(sorted(vf(v) for v in end))==arcs[ff(a),ff(b)]
            full_checks+=1
        if orient==1:
            for (i,v),(a,b) in flag_to_arc.items():
                assert flag_to_arc[pi[i],vf(v)]==(ff(a),ff(b))
                rot_checks+=1

# Native triadic cyclic permutation in the path label has a three-cycle;
# an odd channel permutation reverses its sign. Verify all diagonal branches
# and recover the complementary Hamming codes by the tangent-area criterion.
C=span([ALL]+[mask(v for v in V if (v>>i)&1) for i in AX])
assert weightdist(C)=={0:1,4:14,8:1}
all_hamming={frozenset(relabel(w,p) for w in C) for p in permutations(V)}
compatible={d for d in all_hamming if d&C=={0,ALL}}
assert len(all_hamming)==30 and len(compatible)==8
branches=[]
base_generators=None
base_G=None
for v in V:
    if v.bit_count()%2: continue
    star=mask(u for u in V if (u^v).bit_count()<=1)
    for hand in (-1,1):
        paths=[]
        for pi in permutations(AX):
            if chirality[v,pi]!=hand: continue
            # These are the three distinct cube-edge paths associated with
            # the same oriented tangent area at this triple intersection.
            seq=[v]
            for i in pi: seq.append(seq[-1]^(1<<i))
            assert seq[-1]==v^7
            paths.append(mask(seq))
        assert len(paths)==3 and paths[0]^paths[1]^paths[2]==ALL
        D=span([ALL,star,paths[0],paths[1]])
        assert D&C=={0,ALL} and weightdist(D)=={0:1,4:14,8:1}
        G={ (a^c)|((b^c)<<8)|((a^b^c)<<16) for a,b,c in product(C,C,D)}
        assert weightdist(G)=={0:1,8:759,12:2576,16:759,24:1}
        assert len(G)==4096
        # Self-duality: check against actual 12 generating words (not C alone).
        Cb=[ALL]+[mask(x for x in V if (x>>i)&1) for i in AX]
        Db=[ALL,star,paths[0],paths[1]]
        gen=[a|(a<<16) for a in Cb]+[(a<<8)|(a<<16) for a in Cb]+[a|(a<<8)|(a<<16) for a in Db]
        assert span(gen)==G
        assert all((w&g).bit_count()%2==0 for w in G for g in gen)
        if v==0 and hand==-1:
            base_generators=gen
            base_G=G
        branches.append((D,dict(diagonal=[v,v^7],handedness=hand,paths=paths,D_words=sorted(D),Golay_weight_distribution=weightdist(G))))
assert {d for d,_ in branches}==compatible

# Strong negative control: for every cube-vertex isometry C is invariant;
# no mere rotation/reflection of C can turn it into a complementary D.
invariant=0
for pi in permutations(AX):
    for flips in V:
        p=tuple(sum((((v>>i)&1)^((flips>>pi[i])&1))<<pi[i] for i in AX) for v in V)
        assert frozenset(relabel(w,p) for w in C)==C
        invariant+=1

# Build an actual code loop (the classical Parker loop) on the selected
# 12-generator Golay code. Factor-set choice is a coordinate convention.
# The three intersection forms below use the geometric arc registration.
B=base_generators
assert B is not None and base_G is not None
n=len(B)
N=1<<n
words=[0]*N
for x in range(1,N):
    bit=x&-x
    words[x]=words[x^bit]^B[bit.bit_length()-1]
assert set(words)==base_G
coords={w:x for x,w in enumerate(words)}
q=[(g.bit_count()//4)%2 for g in B]
b={(i,j):((B[i]&B[j]).bit_count()//2)%2 for i,j in combinations(range(n),2)}
a={(i,j,k):(B[i]&B[j]&B[k]).bit_count()%2 for i,j,k in combinations(range(n),3)}
# f(x,y) = linear-linear + quadratic + sum of all three xxy
# orientations for each cubic monomial. It is linear in y.
M=[0]*N
for x in range(N):
    m=0
    for i in range(n):
        if q[i] and ((x>>i)&1): m^=1<<i
    for (i,j),value in b.items():
        if value and ((x>>i)&1): m^=1<<j
    for (i,j,k),value in a.items():
        if not value: continue
        for u,v,w in ((i,j,k),(i,k,j),(j,k,i)):
            if ((x>>u)&1) and ((x>>v)&1): m^=1<<w
    M[x]=m

def theta(x,y): return (M[x]&y).bit_count()%2

def multiply(u,v):
    x,s=u; y,t=v
    return (x^y,s^t^theta(x,y))

def assoc(x,y,z): return theta(x,y)^theta(x^y,z)^theta(y,z)^theta(x,y^z)

assert all(theta(x,x)==(w.bit_count()//4)%2 for x,w in enumerate(words))
assert all(theta(0,x)==theta(x,0)==0 for x in range(N))
# Exhaust every pair (16,777,216). Use Python integer operations and no sampling.
for x,w in enumerate(words):
    mx=M[x]
    for y,u in enumerate(words):
        assert (((mx&y).bit_count()^(M[y]&x).bit_count())&1)==(((w&u).bit_count()//2)&1)
# The explicit polynomial factor set proves trilinearity of the coboundary;
# check all 12^3 ordered basis triples and a reproducible set of full triples.
for i,j,k in product(range(n),repeat=3):
    assert assoc(1<<i,1<<j,1<<k)==(B[i]&B[j]&B[k]).bit_count()%2
import random
rng=random.Random(20261203)
for _ in range(20000):
    x,y,z=[rng.randrange(N) for _ in range(3)]
    assert assoc(x,y,z)==(words[x]&words[y]&words[z]).bit_count()%2
    X,Y,Z=(x,0),(y,0),(z,0)
    # Moufang identity (XY)(ZX)=X((YZ)X).
    assert multiply(multiply(X,Y),multiply(Z,X))==multiply(X,multiply(multiply(Y,Z),X))
# Radical of the trilinear form (test all 4096 words against basis pairs).
radical=[w for w in words if all((w&B[i]&B[j]).bit_count()%2==0 for i,j in combinations(range(n),2))]
assert set(radical)=={0,(1<<24)-1}
assert all((w&u).bit_count()%4==0 for w in radical for u in words)
# Geometric nonassociativity witness from the v=0, negative-handed branch:
# a0 = cube bit 0, a1 = cube bit 1, c = path 0,1,5,7.
a0=mask(v for v in V if v&1)
a1=mask(v for v in V if v&2)
c=mask([0,1,5,7])
X=(coords[a0|(a0<<16)],0)
Y=(coords[(a1<<8)|(a1<<16)],0)
Z=(coords[c|(c<<8)|(c<<16)],0)
left=multiply(multiply(X,Y),Z)
right=multiply(X,multiply(Y,Z))
assert left[0]==right[0] and left[1]^right[1]==1
intersection=words[X[0]]&words[Y[0]]&words[Z[0]]
assert intersection==1<<23
parker={'branch':{'diagonal':[0,7],'handedness':-1},'size':2*N,'basis':B,'square_checks':N,'commutator_checks':N*N,'basis_associator_checks':n**3,'sample_full_associator_and_Moufang_checks_each':20000,'radical_words':sorted(radical),'center_size':2*len(radical),'witness':{'X':words[X[0]],'Y':words[Y[0]],'Z':words[Z[0]],'weights':[words[t[0]].bit_count() for t in (X,Y,Z)],'triple_intersection_coordinate':23,'left':{'word':words[left[0]],'sign_bit':left[1]},'right':{'word':words[right[0]],'sign_bit':right[1]}}}

# 2D grid: count combinatorial contacts in a periodic square lattice with
# m>=3 (each local pattern has 4 neighbours). Each elementary square has
# 4 circle centres equidistant at its centre, at d/sqrt(2).
m=5
sites=list(product(range(m),repeat=2))
links={tuple(sorted((p,((p[0]+a)%m,(p[1]+b)%m)))) for p in sites for a,b in ((1,0),(-1,0),(0,1),(0,-1))}
assert len(links)==2*m*m
# With r^2=1/2, face-neighbour squared distance 1 < 4r^2;
# diagonal squared distance 2 = 4r^2, i.e. tangency only.
# 3D at the cubic covering radius sqrt(3)/2 the edge-diagonal neighbours
# overlap, so nearest-neighbour-only positive-volume overlap is impossible.
assert 4*sp.Rational(1,2)==2 and 4*sp.Rational(3,4)==3

print(json.dumps({
    'scope':'conditional idealization of the sketch; exact incidence and sign checks; classical Parker loop reconstructed; no Monster multiplication, physical law, or native recurrence derived',
    'sphere': {'h':'1/sqrt(3)','circle_count_global':6,'circle_count_relevant_to_each_patch':5,'vertices':8,'arcs':24,'double_lenses':12,'single_regions':6,'Euler_characteristic':8-24+18,'arc_midpoints':len(arc_midpoints),'midpoints_per_coordinate_plane':8,'arc_midpoint_circular_gaps_degrees_approx':[float((2*sp.atan(sp.sqrt(2))-sp.pi/2)*180/sp.pi),float((sp.pi-2*sp.atan(sp.sqrt(2)))*180/sp.pi)]},
    'exact_checks':{'circle_arc_actions':full_checks,'proper_rotation_flag_actions':rot_checks,'oriented_pair_area_checks':len(chirality),'path_reversal_checks':len(chirality),'cube_isometries_preserving_C':invariant,'Hamming_relabelings':len(all_hamming),'complementary_codes':len(compatible),'recovered_codes':len(branches)},
    'block_counts':{'three_axis_pairs':[8,8,8],'two_parity_tetrahedra':[12,12],'symmetric_pair_counts':[comb(13,2),12*12,comb(13,2)],'total':comb(25,2)},
    'branches':[r for d,r in branches],
    'Parker_loop':parker,
    'planar_and_3d':{'planar_spacing':1,'planar_circle_radius':'1/sqrt(2)','periodic_test_grid':m,'sites':len(sites),'adjacent_lens_pairs':len(links),'3d_face_only_overlap_max_radius':'1/sqrt(2)','3d_covering_radius':'sqrt(3)/2'}
},indent=2))
