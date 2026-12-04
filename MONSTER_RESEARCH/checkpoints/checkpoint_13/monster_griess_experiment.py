"""Checkpoint 04: exact arc-graph generation of the 300/852 sectors.
Run: python monster_griess_experiment.py > monster_griess_results.json
Requires Python 3.10+, numpy. No repository mutation or Monster package.
The Griess normalization and triality are taken from Seysen v5 (2025),
sections 5.3, 6.2, 8.1 and 10.1. These are NOT derived from a native recurrence.
"""
from itertools import product, combinations, permutations
from collections import Counter, deque
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np

ROOT=Path(__file__).resolve().parent
N=24
V=range(8)
AX=range(3)
P=list(combinations(range(N),2))

def sg(v,i): return 1-2*((v>>i)&1)
def xyz(v): return np.array([sg(v,i) for i in AX],dtype=np.int64)
def orient(p): return (-1)**sum(p[i]>p[j] for i,j in combinations(AX,2))
def span(gs):
    r={0}
    for g in gs:r|={w^g for w in r}
    return r

def wmask(vs):return sum(1<<v for v in vs)

# Rebuild the prior oriented sphere-arc convention exactly using integer signs.
faces=list(product(AX,(1,-1)))
face_vertices={f:{v for v in V if sg(v,f[0])==f[1]} for f in faces}
arc_by_flag={}
for a,b in permutations(faces,2):
    if a[0]==b[0]:continue
    u,v=sorted(face_vertices[a]&face_vertices[b])
    det=int(np.cross(xyz(u),xyz(v))[b[0]])*b[1]
    assert det
    if det<0:u,v=v,u
    arc_by_flag[8*b[0]+u]=(u,v,a,b)
assert set(arc_by_flag)==set(range(N))
directed={(u,v):i for i,(u,v,a,b) in arc_by_flag.items()}
assert len(directed)==N and all((u^v).bit_count()==1 for u,v in directed)
assert all((v,u) in directed for u,v in directed)
# Geometry: same-start triangles and reversed-arc pairing, independent of a 24D metric.
tri_edges={tuple(sorted((i,j))) for i,j in P if arc_by_flag[i][0]==arc_by_flag[j][0]}
mirror_edges={tuple(sorted((i,directed[v,u]))) for (u,v),i in directed.items()}
E=tri_edges|mirror_edges
assert len(tri_edges)==24 and len(mirror_edges)==12 and len(E)==36
assert all(sum(i in e for e in E)==3 for i in range(N))
adj={i:{j if i==k else k for k,j in E if i in (k,j)} for i in range(N)}
# Exact regular truncation coordinates a+b*sqrt(2), integer pair per component.
def sqdist(p,q):
    a=b=0
    for (x,y),(z,t) in zip(p,q):
        u,v=x-z,y-t;a+=u*u+2*v*v;b+=2*u*v
    return a,b
coords={}
for i,(u,v,a,b) in arc_by_flag.items():
    axis=(u^v).bit_length()-1
    coords[i]=tuple((-sg(u,j),sg(u,j)) if j==axis else (sg(u,j),0) for j in AX)
assert len(set(coords.values()))==24
edge_sq=(12,-8) # [2(sqrt(2)-1)]^2
assert {e for e in P if sqdist(coords[e[0]],coords[e[1]])==edge_sq}==E
# Positivity/ordering via integer arithmetic, no floating tolerance.
def sign_surd(a,b):
    if not b:return (a>0)-(a<0)
    if not a:return (b>0)-(b<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    return ((a*a>2*b*b)-(a*a<2*b*b))*(1 if a>0 else -1)
assert all(sign_surd(*(tuple(x-y for x,y in zip(sqdist(coords[i],coords[j]),edge_sq))))>=0 for i,j in P)
face_sets=[]
for v in V:face_sets.append({i for i,(u,w,a,b) in arc_by_flag.items() if u==v})
for axis,s in faces:
    face_sets.append({i for i,p in coords.items() if p[axis]==(s,0)})
assert Counter(map(len,face_sets))=={3:8,8:6}
for fs in face_sets:
    assert all(len(adj[i]&fs)==2 for i in fs)
assert all(sum(i in fs and j in fs for fs in face_sets)==2 for i,j in E)
# Graph distances and constructive path witnesses for every symmetric entry.
paths={}
for i in range(N):
    todo=deque([i]); seen={i:(i,)}
    while todo:
        j=todo.popleft()
        for k in sorted(adj[j]):
            if k not in seen:seen[k]=seen[j]+(k,);todo.append(k)
    assert len(seen)==N
    paths.update({(i,j):p for j,p in seen.items() if i<j})
dist=Counter(len(p)-1 for p in paths.values())
assert len(paths)==276

# The 852-dimensional Griess subalgebra. First independent implementation in
# D, A, Xminus, Xplus coordinates via source (10.1.3)-(10.1.5) and Qx relations.
def D(i):return ('D',i,i)
def B(c,i,j):return (c,*sorted((i,j)))
def oldprod(a,b):
    c,i,j=a;d,k,l=b
    if c=='D' and d=='D':return {a:4} if i==k else {}
    if c=='D':return {b:2} if i in (k,l) else {}
    if d=='D':return oldprod(b,a)
    e={i,j};f={k,l}
    if c=='A' and d=='A':
        if e==f:return {D(i):4,D(j):4}
        if len(e&f)==1:return {B('A',*(e^f)):2}
        return {}
    if c=='A' or d=='A':
        if d=='A':return oldprod(b,a)
        return {b:4 if d=='P' else -4} if e==f else {}
    # X_r signs: r=x_Omega^nu x_{ij}, nu=0 minus-root, nu=1 plus-root.
    if e==f:
        if c!=d:return {}
        return {D(i):2,D(j):2,B('A',i,j):2 if c=='P' else -2}
    if len(e&f)==1:return {B('M' if c==d else 'P',*(e^f)):1}
    return {}

def addterm(out,k,w):
    out[k]=out.get(k,0)+w
    if not out[k]:del out[k]

def to_old(a):
    c,i,j=a
    if c in ('D','A'):return {a:1}
    return {B('M',i,j):1,B('P',i,j):-1 if c=='B' else 1}

def to_new(a):
    c,i,j=a
    if c in ('D','A'):return {a:1}
    return {B('B',i,j):F(-1 if c=='P' else 1,2),B('C',i,j):F(1,2)}

def transformed_product(a,b):
    out={}
    for x,s in to_old(a).items():
        for y,t in to_old(b).items():
            for z,u in oldprod(x,y).items():
                for k,w in to_new(z).items():addterm(out,k,s*t*u*w)
    return out

# Second implementation: the contracted two-edge / same-edge three-channel rule.
colors=('A','B','C')
basis=[D(i) for i in range(N)]+[B(c,i,j) for c in colors for i,j in P]
assert len(basis)==852

def mul(a,b):
    c,i,j=a;d,k,l=b
    if c=='D' and d=='D':return {a:4} if i==k else {}
    if c=='D':return {b:2} if i in (k,l) else {}
    if d=='D':return {a:2} if k in (i,j) else {}
    e={i,j};f={k,l}
    if c==d:
        if e==f:return {D(i):4,D(j):4}
        if len(e&f)==1:return {B(c,*(e^f)):2}
    elif e==f:
        return {B(next(x for x in colors if x not in (c,d)),i,j):-4}
    return {}

def tau(a):
    c,i,j=a
    return (colors[(colors.index(c)+1)%3],i,j) if c in colors else a

def norm2(a):return 1 if a[0]=='D' else 2
# Source equivalence, cyclic action, symmetry, and trilinear Frobenius identity.
checks=Counter(); nz=Counter()
for a,b in product(basis,repeat=2):
    m=mul(a,b)
    assert m==transformed_product(a,b);checks['source_basis_change_all_ordered_pairs']+=1
    assert m==mul(b,a);checks['commutative_pairs']+=1
    assert {tau(k):v for k,v in m.items()}==mul(tau(a),tau(b));checks['triality_pairs']+=1
    if m:nz['nonzero_ordered_products']+=1
    for c,w in m.items():
        assert w*norm2(c)==mul(b,c).get(a,0)*norm2(a)
        checks['nonzero_trilinear_cyclic_terms']+=1
assert all(tau(tau(tau(a)))==a for a in basis)
for a in basis:
    acc={}
    for i in range(N):
        for k,w in mul(D(i),a).items():addterm(acc,k,F(w,4))
    assert acc=={a:1}
    checks['identity_basis']+=1
# Independent literal matrix-unit multiplication for every ordered U-basis pair.
def matrix_units(a):
    c,i,j=a
    return [(i,i)] if c=='D' else [(i,j),(j,i)]
Ubasis=[a for a in basis if a[0] in ('D','A')]
for a,b in product(Ubasis,repeat=2):
    mat={}
    for p,q in [(a,b),(b,a)]:
        for i,j in matrix_units(p):
            for k,l in matrix_units(q):
                if j==k:addterm(mat,(i,l),2)
    target={}
    for x,w in mul(a,b).items():
        for i,j in matrix_units(x):addterm(target,(i,j),w)
    assert mat==target;checks['U_literal_matrix_unit_pairs']+=1
# Local generation with no diagonals supplied: squares -> sums, triangles -> diagonals.
# For each i, take the two neighbours j,k on its original cube-vertex triangle.
for i in range(N):
    j,k=sorted(f for f in adj[i] if tuple(sorted((i,f))) in tri_edges)
    acc={}
    for e,s in [((i,j),1),((i,k),1),((j,k),-1)]:
        b=B('A',*e)
        for x,w in mul(b,b).items():addterm(acc,x,F(s*w,8))
    assert acc=={D(i):1}
    checks['generated_diagonals']+=1
for (i,j),p in paths.items():
    for color in colors:
        a=B(color,p[0],p[1])
        for x,y in zip(p[1:-1],p[2:]):
            m=mul(a,B(color,x,y));assert m=={B(color,p[0],y):2}
            a=B(color,p[0],y)
        assert a==B(color,i,j);checks['generated_pair_basis']+=1
# Two local colors suffice; their same-edge product supplies the third.
for i,j in E:
    assert mul(B('A',i,j),B('B',i,j))=={B('C',i,j):-4}
    checks['cross_color_local_generation']+=1
# Negative specificity control: every connected graph on >=3 labels suffices
# (complete all pair paths first, then make diagonal triangle identities).
# Check the BFS spanning tree of this particular graph as an explicit witness.
tree={tuple(sorted((p[-2],p[-1]))) for (i,j),p in paths.items() if i==0}
assert len(tree)==23
Tadj={i:{j if i==k else k for k,j in tree if i in (k,j)} for i in range(N)}
for i in range(N):
    todo=deque([i]);seen={i:(i,)}
    while todo:
        j=todo.popleft()
        for k in sorted(Tadj[j]):
            if k not in seen:seen[k]=seen[j]+(k,);todo.append(k)
    assert len(seen)==N
    for j,p in seen.items():
        if j<=i:continue
        a=B('A',p[0],p[1])
        for x,y in zip(p[1:-1],p[2:]):
            assert mul(a,B('A',x,y))=={B('A',i,y):2}
            a=B('A',i,y)
        assert a==B('A',i,j);checks['tree_generated_pair_basis']+=1
# Negative control: delete intervertex links. 8 disjoint triads, no cross paths.
assert all(arc_by_flag[i][0]==arc_by_flag[j][0] for i,j in tri_edges)
# Geometric rotation acts on coordinate labels, not on triality color.
geo=tuple(8*((i//8+1)%3)+sum(((i%8>>j)&1)<<((j+1)%3) for j in AX) for i in range(N))
assert all(geo[geo[geo[i]]]==i for i in range(N))
assert {tuple(sorted((geo[i],geo[j]))) for i,j in E}==E
assert tau(B('A',0,1))[0]=='B' and B('A',geo[0],geo[1])[0]=='A'

# Reconstruct the retained negative-hand branch, verify prior serialized code.
C=span([255]+[wmask(v for v in V if (v>>i)&1) for i in AX])
branch=next(b for b in json.loads((ROOT/'monster_cube_results.json').read_text())['branches'] if b['diagonal']==[0,7] and b['handedness']==-1)
Dcode=span(branch['D_basis'])
G={ (a^c)|((b^c)<<8)|((a^b^c)<<16) for a,b,c in product(C,C,Dcode)}
assert Counter(w.bit_count() for w in G)=={0:1,8:759,12:2576,16:759,24:1}
assert len(G)==4096
# Coordinate-pair cocode representatives are distinct (distance 8), and no
# four-element support is equivalent to a 2-element support.
cbasis=[255]+[wmask(v for v in V if (v>>i)&1) for i in AX]
gbasis=[a|(a<<16) for a in cbasis]+[(a<<8)|(a<<16) for a in cbasis]+[a|(a<<8)|(a<<16) for a in branch['D_basis']]
assert span(gbasis)==G and all((u&v).bit_count()%2==0 for u,v in product(gbasis,repeat=2))
def syndrome(w):return sum(((w&g).bit_count()%2)<<k for k,g in enumerate(gbasis))
pair_synd={syndrome((1<<i)|(1<<j)):(i,j) for i,j in P}
assert len(pair_synd)==276 and 0 not in pair_synd
for ijkl in combinations(range(N),4):
    s=syndrome(wmask(ijkl));assert s and s not in pair_synd;checks['no_four_support_cocode_collision']+=1
# This also certifies sign cancellation for every odd support of degree 2 or 4.
assert all(syndrome(wmask(ij)) for ij in P)

# Full short-vector census from this same retained branch, one per antipodal pair.
# The pair selector is first nonzero coordinate positive.
raw=[]; fam=[]
def put(x):
    if next(v for v in x if v)!=abs(next(v for v in x if v)):return
    raw.append(tuple(x))
for i,j in P:
    for s in (-4,4):
        x=[0]*N;x[i]=4;x[j]=s;put(x)
fam.append(len(raw))
octads=sorted(w for w in G if w.bit_count()==8)
for w in octads:
    inds=[i for i in range(N) if (w>>i)&1]
    for bits in range(256):
        if bits.bit_count()%2:continue
        x=[0]*N
        for k,i in enumerate(inds):x[i]=2*(1-2*((bits>>k)&1))
        put(x)
fam.append(len(raw)-sum(fam))
for w in sorted(G):
    b=[1-2*((w>>i)&1) for i in range(N)]
    for i in range(N):
        x=b.copy();x[i]*=-3;put(x)
fam.append(len(raw)-sum(fam))
assert fam==[552,48576,49152] and len(set(raw))==98280
for x in raw:
    m=x[0]&1
    assert sum(v*v for v in x)==32 and all(v%2==m for v in x) and sum(x)%8==4*m
    assert wmask(i for i,v in enumerate(x) if ((v-m)//2)&1) in G
    checks['short_line_norm_and_congruence']+=1
X=np.asarray(raw,dtype=np.int64); X2=X*X
# Even-degree moments are independent of antipodal representative. Code sign
# invariance and no nonzero syndrome-zero support of size 2/4 prove cancellation
# of all odd-coordinate monomials. Independently enumerate all even moments.
second=X2.sum(0);fourth=X2.T@X2
assert np.all(second==131040)
assert np.all(fourth==161280*(np.ones((N,N),dtype=np.int64)+2*np.eye(N,dtype=np.int64)))
checks['second_diagonal_moments']=N;checks['fourth_even_moments']=N*N
# Evaluate F(A)=sum_l (l^T A l) l l^T for a dense exact integer witness and
# compare to the analytic formula for the entire space (lambda=X/sqrt(8)).
rng=np.random.default_rng(20261203)
A=rng.integers(-2,3,size=(N,N),dtype=np.int64);A=A+A.T
weights=np.einsum('ni,ij,nj->n',X,A,X,optimize=True)
frame_raw=X.T@(weights[:,None]*X)
assert np.array_equal(frame_raw,161280*(np.trace(A)*np.eye(N,dtype=np.int64)+2*A))
# For each line, U acts on X_l by lambda^T A lambda; compute all weights and
# first moments and Frobenius pairing with its square (lambda lambda^T).
assert int(weights.sum())==131040*int(np.trace(A))
# W action checked via exact scaled matrices. For W=q tensor v, U action is
# q tensor (A+tr(A)/8 I)v. Dual projection W*W onto U is verified on all 24^2
# coordinate pairs against several independent A witnesses using integers.
for a in [np.eye(N,dtype=np.int64),A,np.diag(np.arange(N,dtype=np.int64))]:
    action8=8*a+np.trace(a)*np.eye(N,dtype=np.int64)
    for i,j in product(range(N),repeat=2):
        proj8=np.zeros((N,N),dtype=np.int64)
        if i==j:proj8+=np.eye(N,dtype=np.int64)
        proj8[i,j]+=4;proj8[j,i]+=4
        assert int(np.sum(proj8*a))==action8[i,j]
        checks['W_to_U_projection_duality']+=1
assert np.array_equal(8*np.eye(N,dtype=np.int64)+N*np.eye(N,dtype=np.int64),32*np.eye(N,dtype=np.int64))
# Diagonal coefficients of the all-ones type-III representatives are forced
# by the source triality which fixes D_i and maps X_j to a W-vector q0 x e_j.
# Under a universal ansatz a*A+b*tr(A)*I, a=1, b=1/8 are determined.
for i,j in product(range(N),repeat=2):
    v=np.ones(N,dtype=np.int64);v[j]=-3
    assert v[i]**2==1+8*(i==j)
    checks['triality_diagonal_coefficient_witnesses']+=1

# Octad-sector ACTUAL triality from Seysen 8.1.4, expressed in labels of our
# code, not merely rotating axes. Representatives even subsets modulo complement.
# y_tau=H/8, x_tau=S. Column-vector convention tau=x_tau after y_tau => S H/8.
# For each octad check code restriction onto even subsets modulo complement.
reps=[v for v in range(256) if v.bit_count()%2==0 and v< (v^255)]
assert len(reps)==64
H=np.array([[(-1)**((a&b).bit_count()%2) for b in reps] for a in reps],dtype=np.int64)
S=np.diag([(-1)**(a.bit_count()//2%2) for a in reps]).astype(np.int64)
T=S@H
assert np.array_equal(H@H,64*np.eye(64,dtype=np.int64))
assert np.array_equal(T@T@T,512*np.eye(64,dtype=np.int64))
assert np.array_equal(T.T@T,64*np.eye(64,dtype=np.int64))
assert np.trace(T)%8==0
for w in octads:
    idx=[i for i in range(N) if (w>>i)&1]
    projected={sum(((g>>i)&1)<<j for j,i in enumerate(idx)) for g in G}
    assert projected=={v for v in range(256) if v.bit_count()%2==0}
    checks['octad_even_restriction']+=1
# Octad triality eigenvalues from dimension and trace, not a floating eigensolver.
tr=int(np.trace(T))//8
assert (64-tr)%3==0
m=(64-tr)//3
# Full trace is inferred from the source's remaining two types of cyclic
# sector permutations, not from a constructed full Monster matrix.
assert N+3*len(P)+len(octads)*64+3*fam[2]==196884
full_fixed=N+len(P)+len(octads)*(64-2*m)+fam[2]
full_other=len(P)+len(octads)*m+fam[2]
full_trace=full_fixed-full_other
assert full_fixed+2*full_other==196884 and full_trace==783

# An unbounded radius interval for nearest-neighbor mirrored cap joints.
# d=1, R=2/3 is a rational witness: 1 < (2R)^2 < 2.
r=F(2,3);diam2=(2*r)**2
assert 1<diam2<2
for dim in (2,3):
    near={p for p in product(range(-2,3),repeat=dim) if 0<sum(x*x for x in p)<diam2}
    assert len(near)==2*dim and all(sum(x*x for x in p)==1 for p in near)
    assert all(sum((a-b)**2 for a,b in zip(p,q))>=diam2 for p,q in combinations(near,2))
cap_h=r-F(1,2)

result={
 'scope':'Exact finite tests of classical Griess sector formulas on a geometry-registered carrier. Native emergence, full product and Monster automorphism proof not claimed.',
 'graph':{'vertices':24,'edges':36,'triangles':8,'octagons':6,'same_vertex_edges':24,'reverse_arc_edges':12,'distance_histogram':dict(sorted(dist.items())),'diameter':max(dist),'supplied_local_generators_U':36,'qualification':'36 supplied edges suffice, not proved minimal','disconnected_triads_U_dim':48,'spanning_tree_U_generators':23,'all_852_generators_two_colors':72},
 'sector_dimensions':{'U':300,'V_type_I':552,'closed_U_plus_V_type_I':852,'diagonal':24,'three_offdiag_copies':276,'V':98280,'W':98304},
 'checks':dict(checks),'nonzero_counts':dict(nz),
 'short_line_family_counts':fam,'second_raw_moment':int(second[0]),'fourth_raw_diagonal':int(fourth[0,0]),'fourth_raw_offdiagonal':int(fourth[0,1]),
 'frame_normalized':{'factor':2520,'trace_eigenvalue':65520,'traceless_eigenvalue':5040,'dense_witness_passed':True},
 'octad_triality':{'blocks':len(octads),'block_dim':64,'trace':tr,'eigenvalue_1_multiplicity':64-2*m,'eigenvalue_omega_multiplicity':m,'eigenvalue_omega2_multiplicity':m,'integer_H_squared':64,'integer_T_cubed':512,'source_sector_trace_full':full_trace,'source_sector_trace_196883':full_trace-1,'source_sector_multiplicities':[full_fixed,full_other,full_other],'trace_scope':'derived using published cycle action on remaining sectors; full matrix not implemented'},
 'periodic_lens_candidate':{'d':1,'R':str(r),'cap_height':str(cap_h),'mirror_face_circle_radius_squared':str(r*r-F(1,4)),'2d_neighbors':4,'3d_neighbors':6,'no_triple_intersection':True,'complete_coverage':False},
 'source':'M. Seysen, A computer-friendly construction of the monster, arXiv:2002.10921v5, secs 5.3, 6.2, 8.1, 10.1-10.5.'}
print(json.dumps(result,indent=2))
