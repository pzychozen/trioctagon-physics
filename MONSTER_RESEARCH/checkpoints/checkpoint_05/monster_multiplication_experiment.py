"""Checkpoint 03: conditional gluing, geometric phase, and code-loop product.
Run in a folder with monster_spherical_results.json (checkpoint 02):
    python monster_multiplication_experiment.py > monster_multiplication_results.json
Python >=3.10, standard library only. No repository edits or native recurrence.
All integer / F2 arithmetic is exact; no fit to the Monster's dimensions.
"""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
PREV = ROOT / 'monster_spherical_results.json'
prior = json.loads(PREV.read_text())
ALL = 255
V = range(8)
AX = range(3)
N = 4096

def mask(vs): return sum(1 << i for i in set(vs))
def span(basis):
    r = {0}
    for g in basis: r |= {u ^ g for u in r}
    return frozenset(r)
def wt(x): return x.bit_count()
def parity(x): return wt(x) & 1
def dot(x,y): return parity(x & y)
def pack(a,b,c): return a | (b << 8) | (c << 16)
def blocks(w): return tuple((w >> (8*i)) & ALL for i in AX)
def block_sum(w):
    a,b,c = blocks(w)
    return a ^ b ^ c
def glue(a,b,c): return pack(a ^ c,b ^ c,a ^ b ^ c)
def dist(code): return dict(sorted(Counter(map(wt,code)).items()))
def relabel(w,p): return mask(p[i] for i in range(len(p)) if w >> i & 1)
def psign(p): return (-1)**sum(p[i]>p[j] for i,j in combinations(AX,2))

def code_basis_words(B):
    W=[0]*(1<<len(B))
    for x in range(1,len(W)):
        j=x&-x
        W[x]=W[x^j]^B[j.bit_length()-1]
    assert len(set(W))==len(W)
    return W

def star(v): return mask(u for u in V if wt(u^v)<=1)
def path(v,p):
    seq=[v]
    for i in p: seq.append(seq[-1]^(1<<i))
    assert seq[-1]==v^7
    return mask(seq)

Cb=[ALL]+[mask(v for v in V if v>>i&1) for i in AX]
C=span(Cb)
assert dist(C)=={0:1,4:14,8:1}
assert all(dot(a,b)==0 for a,b in product(C,repeat=2))
# Independently enumerate all doubly-even self-dual length-8 codes:
# all-one is forced by even weights + self-duality; complete with 3 weight-4 words.
weight4=[mask(s) for s in combinations(V,4)]
codes=set(); candidate_basis_count=0
for a,b,c in combinations(weight4,3):
    if dot(a,b) or dot(a,c) or dot(b,c): continue
    D=span([ALL,a,b,c])
    if len(D)!=16: continue
    assert dist(D)=={0:1,4:14,8:1}
    assert all(dot(u,v)==0 for u,v in product([ALL,a,b,c],repeat=2))
    codes.add(D); candidate_basis_count+=1
assert len(codes)==30
# U is the pair-repetition sector, fixed by the previous construction.
Ub=[glue(a,0,0) for a in Cb]+[glue(0,b,0) for b in Cb]
U=span(Ub)
assert len(U)==256 and all(wt(w)%4==0 for w in U)
# All 65536 vectors of U^perp, generated from (r+a,r+b,r), r arbitrary.
Up={pack(r^a,r^b,r) for r,a,b in product(range(256),C,C)}
assert len(Up)==65536 and all(not any(dot(w,u) for u in Ub) for w in Up)
fibres=Counter(map(block_sum,Up))
assert set(fibres)==set(range(256)) and set(fibres.values())=={256}
assert {w for w in Up if block_sum(w)==0}==U
# Independently verify quotient dot and mod-4 quadratic relation on a 16-basis
# and every vector; dot compatibility extends by bilinearity.
Upb=[pack(a,0,0) for a in Cb]+[pack(0,b,0) for b in Cb]+[pack(1<<i,1<<i,1<<i) for i in V]
assert len(span(Upb))==65536
assert all(dot(x,y)==dot(block_sum(x),block_sum(y)) for x,y in product(Upb,repeat=2))
assert all((wt(w)+wt(block_sum(w)))%4==0 for w in Up)
# Exhaust the 30 extensions. No selection by group dimension or loop data.
compatible=set(); ext_dist=Counter(); extension_checks=0
for D in codes:
    G={glue(a,b,c) for a,b,c in product(C,C,D)}
    assert len(G)==4096 and all(w in Up for w in G)
    assert G=={w for w in Up if block_sum(w) in D}
    assert all(wt(w)%4==0 for w in G)
    # Orthogonality follows by quotient dot identity, verified above.
    d=min(wt(w) for w in G if w)
    ext_dist[d]+=1
    assert (d==8)==(C&D=={0,ALL})
    if d==8:
        compatible.add(D)
        assert dist(G)=={0:1,8:759,12:2576,16:759,24:1}
    else: assert d==4
    extension_checks+=1
assert ext_dist=={4:22,8:8}
# Reconstruct all geometry branches from signed area sign, as at checkpoint 02.
branches={}
for v in V:
    if parity(v): continue
    for hand in (-1,1):
        paths=[path(v,p) for p in permutations(AX) if (-1)**wt(v)*psign(p)==hand]
        assert len(paths)==3 and paths[0]^paths[1]^paths[2]==ALL
        D=span([ALL,star(v),paths[0],paths[1]])
        branches[(v,hand)]=(D,paths)
assert {d for d,p in branches.values()}==compatible
assert {frozenset(b['D_words']) for b in prior['branches']}==compatible
# Every geometric branch contains the same octonion-support pattern, not
# merely the reference branch. The lifted repeated masks have weights 12.
for (v,hand),(D,pths) in branches.items():
    S0,P0,Q0=star(v),pths[0],pths[1]
    small=span([S0,P0,Q0])
    assert len(small)==8 and dist(small)=={0:1,4:7}
    assert wt(S0&P0&Q0)==1
    assert all(wt(x&y)==2 for x,y in combinations(sorted(small-{0}),2))
# The reference branch is retained, not tuned. Reorder the generators so
# the three geometric generators of the D diagonal come first.
D,paths=branches[(0,-1)]
S,P,Q=star(0),paths[0],paths[1]
Db=[S,P,Q,ALL]
B=[glue(0,0,c) for c in Db]+Ub
W=code_basis_words(B); coords={w:x for x,w in enumerate(W)}
assert set(W)=={glue(a,b,c) for a,b,c in product(C,C,D)}
oldB=prior['Parker_loop']['basis']
oldW=code_basis_words(oldB); oldcoords={w:x for x,w in enumerate(oldW)}
assert set(W)==set(oldW)

# q from accumulating the three outgoing arc occupancies at each vertex.
# Each vertex provides an integer 0..3, not its parity. Reduce the *total*
# mod 8; the final high bit is q because the lower two bits are zero.
def q_phase(w):
    a,b,c=blocks(w)
    acc=0
    for v in V: acc=(acc+((a>>v)&1)+((b>>v)&1)+((c>>v)&1))&7
    assert acc in (0,4)
    return acc>>2

def q_split(a,b,c):
    return ((wt(c)//4)+(wt(a&b)//2)+wt(a&c)+wt(b&c)+wt(a&b&c))&1
qv=[q_phase(w) for w in W]
assert all(qv[x]==(wt(w)//4)&1 for x,w in enumerate(W))
assert all(q_split(a,b,c)==qv[coords[glue(a,b,c)]] for a,b,c in product(C,C,D))
# Recover algebraic normal form by Mobius transform from only the q samples.
# The construction below does not take the previous intersection coefficients.
coef=qv.copy(); n=len(B)
for i in range(n):
    for m in range(N):
        if m>>i&1: coef[m]^=coef[m^(1<<i)]
terms=[m for m,c in enumerate(coef) if c]
assert all(1<=wt(m)<=3 for m in terms)
term_degrees=Counter(map(wt,terms))
# A normalized factor set, linear in the right argument: distribute each
# square monomial to x_i y_i, pair to x_i y_j, triple to three xxy terms.
# This is the standard cubic polarization construction, with the newly
# recovered q as its only algebraic input (plus ordered basis).
M=[0]*N
for m in terms:
    inds=[i for i in range(n) if m>>i&1]
    for j in inds if len(inds)!=2 else inds[1:]:
        left=m^(1<<j)
        if not left: left=m
        for x in range(N):
            if x&left==left: M[x]^=1<<j

def theta(x,y): return parity(M[x]&y)
def mult(a,b):
    x,s=a; y,t=b
    return (x^y,s^t^theta(x,y))
def assoc(x,y,z): return theta(x,y)^theta(x^y,z)^theta(y,z)^theta(x,y^z)
assert all(theta(x,0)==theta(0,x)==0 and theta(x,x)==qv[x] for x in range(N))
# Since theta is linear in y and degree <=2 in x, and only distinct-index
# cubic monomials are used, its coboundary is trilinear. Basis suffices.
for i,j,k in product(range(n),repeat=3):
    assert assoc(1<<i,1<<j,1<<k)==parity(B[i]&B[j]&B[k])
# Independent exhaustive check of commutation and polarization at every pair.
# Also recover the previous factor-set construction in its own basis and
# check equality up to a rephasing, not just matching loop sizes.
oldM=[0]*N
for i in range(n):
    if (wt(oldB[i])//4)&1:
        for x in range(N):
            if x>>i&1: oldM[x]^=1<<i
for i,j in combinations(range(n),2):
    if (wt(oldB[i]&oldB[j])//2)&1:
        for x in range(N):
            if x>>i&1: oldM[x]^=1<<j
for i,j,k in combinations(range(n),3):
    if parity(oldB[i]&oldB[j]&oldB[k]):
        for u,v,w in ((i,j,k),(i,k,j),(j,k,i)):
            left=(1<<u)|(1<<v)
            for x in range(N):
                if x&left==left: oldM[x]^=1<<w
# Pull back old theta to new coordinates, again linear in the right arg.
old_indices=[oldcoords[w] for w in W]
old_unit=[old_indices[1<<i] for i in range(n)]
Mold=[mask(i for i in range(n) if parity(oldM[z]&old_unit[i])) for z in old_indices]
delta=[a^b for a,b in zip(M,Mold)]
rephase=[0]*N
for x in range(1,N):
    j=x&-x; p=x^j
    rephase[x]=rephase[p]^parity(delta[p]&j)
assert any(rephase)
for x,w in enumerate(W):
    mx=M[x]; qx=qv[x]; hx=rephase[x]; dx=delta[x]
    for y,u in enumerate(W):
        bb=(wt(w&u)//2)&1
        assert (parity(mx&y)^parity(M[y]&x))==bb
        assert (qx^qv[y]^qv[x^y])==bb
        assert parity(dx&y)==(hx^rephase[y]^rephase[x^y])

# Exact octonion subloop: span of the repeated S,P,Q supports.
# Standard octonion Fano-plane convention; indices sum by XOR.
assert [wt(w) for w in W[:8]]==[0]+[12]*7
assert all(parity(W[i]&W[j]&W[k])==(int(k not in (0,i,j,i^j)) if i and j and i!=j else 0) for i,j,k in product(range(8),repeat=3))
Fano=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
fano={}
for i,j,k in Fano:
    for a,b,c in ((i,j,k),(j,k,i),(k,i,j)):
        assert a^b==c
        fano[a,b]=0; fano[b,a]=1

def fo(a,b):
    if a==0 or b==0:return 0
    if a==b:return 1
    return fano[a,b]
# Find explicitly a gauge fixing the 3 generator signs that gives the
# standard octonion table. Test all 16*16 signed products.
og=[0]*8
for x in range(1,8):
    j=x&-x; p=x^j
    og[x]=og[p]^theta(p,j)^fo(p,j)
assert all(theta(x,y)^og[x]^og[y]^og[x^y]==fo(x,y) for x,y in product(range(8),repeat=2))
for x,s,y,t in product(range(8),range(2),range(8),range(2)):
    u,v=mult((x,s),(y,t)); assert (u,v^og[u])==(x^y,s^og[x]^t^og[y]^fo(x,y))
# The full repeated D is octonion loop times C2; all-one commutes and
# associates, with square +1. Verify direct product for all 32^2 pairs.
for x in range(16):
    assert qv[x]==qv[x&7]
for x,y in product(range(16),repeat=2):
    assert theta(x,y)==theta(x&7,y&7)
# No independent per-outgoing-vertex local sign rule can reproduce q:
# On repeated words each local diagonal input is one bit; q nonlinear.
# Even more direct: S,P,S xor P have q=1, and local bits XOR, so any
# normalized sum of local single-bit functions would have zero defect.
assert qv[1]==qv[2]==qv[3]==1
# Independently test all 256 vertex-linear q candidates on repeated D.
local_candidates=0
for weights in range(256):
    if all(parity(weights&blocks(W[x])[0])==qv[x] for x in range(16)):
        local_candidates+=1
assert local_candidates==0
# Simple sign-bit encoding of the two oriented tetrahedra (no occupancy
# dependent transport) cannot give this code even as a repeated state.
parity_tetra=mask(v for v in V if parity(v))
assert parity_tetra in C and parity_tetra not in D
assert pack(parity_tetra,parity_tetra,parity_tetra) not in coords
# Controls: plain XOR with extra independent sign is associative and has
# same carrier, so the geometry cannot force the chosen product alone.
assert assoc(1,2,4)==1
assert theta(1,1)==1

# Test the physical C3 rotation of the selected diagonal (cyclic permutation
# of Cartesian axes and its corresponding vertex bits); same block action
# as native triadic permutation, but not the native dynamical recurrence.
pi=(1,2,0)
def vertex_rotate(v): return sum(((v>>i)&1)<<pi[i] for i in AX)
p24=[8*pi[i]+vertex_rotate(v) for i in AX for v in V]
R=[coords[relabel(w,p24)] for w in W]
assert len(set(R))==N and all(R[R[R[x]]]==x and qv[R[x]]==qv[x] for x in range(N))
# Lift the rotation by a section-dependent function k, using uniqueness of
# factor sets; check it exhaustively. Correct its order if needed with an
# invariant linear character (order is odd, so a canonical correction exists).
MR=[mask(i for i in range(n) if theta(R[x],R[1<<i])) for x in range(N)]
rot_delta=[a^b for a,b in zip(M,MR)]
k=[0]*N
for x in range(1,N):
    j=x&-x; p=x^j; k[x]=k[p]^parity(rot_delta[p]&j)
chi=[k[x]^k[R[x]]^k[R[R[x]]] for x in range(N)]
chi_mask=mask(i for i in range(n) if chi[1<<i])
assert all(chi[x]==parity(chi_mask&x) and chi[R[x]]==chi[x] for x in range(N))
k=[a^b for a,b in zip(k,chi)]
assert all(k[x]^k[R[x]]^k[R[R[x]]]==0 for x in range(N))
rotation_counterexample=None
rotation_failures=0
for x,w in enumerate(W):
    dx=rot_delta[x]; kx=k[x]
    for y,u in enumerate(W):
        diff=parity(dx&y)
        assert diff==(kx^k[y]^k[x^y])
        if diff:
            rotation_failures+=1
            if rotation_counterexample is None: rotation_counterexample={'word_x':w,'word_y':u,'theta_before':theta(x,y),'theta_after':theta(R[x],R[y])}
assert rotation_failures>0
# The apparent sign correction is a section issue, not an invariant anomaly.
# Choose a positive lift at one point per R-orbit and transport it around the
# orbit; this makes R strictly permutation-only in the adapted section.
adapt=[None]*N
for x in range(N):
    if adapt[x] is not None: continue
    adapt[x]=0
    y=R[x]
    while y!=x:
        prev=R[R[y]]
        adapt[y]=adapt[prev]^k[prev]
        y=R[y]
assert all(adapt[x]^adapt[R[x]]==k[x] for x in range(N))
# Since delta(theta) under R equals delta(k), the adapted factor set is
# invariant by the coboundary identity. Check the equality independently.
for x in range(N):
    rx=R[x]; hx=adapt[x]; hrx=adapt[rx]
    for y in range(N):
        ry=R[y]
        assert (theta(x,y)^hx^adapt[y]^adapt[x^y])==(theta(rx,ry)^hrx^adapt[ry]^adapt[rx^ry])
# For three repeated masks, R acts as a three-cycle on the shortest paths
# (up to any section signs). No claim of a full triality group.
path_cycle=[paths.index(relabel(p,[vertex_rotate(v) for v in V])) for p in paths]
assert path_cycle in ([1,2,0],[2,0,1])

# Provide physical labels for the octonion generators: (owner axis, outgoing
# vertex), the arc identification from checkpoint 02. A word is just a set
# of these labels, not an ambient vector.
def flags(w): return [[i,v] for i in AX for v in V if w>>(8*i+v)&1]
res={
 'scope':'Conditional construction from checkpoint 02. No native recurrence or Griess product derived. Exact integer and F2 calculations.',
 'input':{'file':PREV.name,'sha256':hashlib.sha256(PREV.read_bytes()).hexdigest()},
 'gluing':{'U_dimension':8,'U_perp_size':len(Up),'quotient_size':len(fibres),'fibre_size':256,'quotient_dot_basis_checks':len(Upb)**2,'quotient_weight_checks':len(Up),'length8_candidate_basis_count':candidate_basis_count,'length8_codes':len(codes),'extensions_checked':extension_checks,'min_weight_distribution':dict(ext_dist),'geometry_branches_matching':len(branches)},
 'phase':{'q_samples':len(qv),'q_split_checks':N,'anf_degree_distribution':dict(term_degrees),'basis':B,'anf_terms':terms,'square_checks':N,'ordered_pair_checks_each_commutator_polarization_gauge':N*N,'basis_associator_checks':n**3,'rephase_nonzero_count':sum(rephase),'full_triples':'proved by trilinearity of explicit polynomial; not exhaustively enumerated'},
 'octonion':{'geometry_branches_with_octonion_supports':len(branches),'star_vertices':[v for v in V if S>>v&1],'path_P_vertices':[v for v in V if P>>v&1],'path_Q_vertices':[v for v in V if Q>>v&1],'basis_support_flags':[flags(w) for w in B[:3]],'common_vertex_mask':S&P&Q,'weights':[wt(w) for w in W[:8]],'squares_q':qv[:8],'Fano_oriented_lines':Fano,'rephase':og,'signed_product_checks':256,'repeated_D_product_coordinate_pair_checks':256,'full_repeated_D_signed_size':32,'product_table_signs':[[theta(i,j) for j in range(8)] for i in range(8)]},
 'locality':{'independent_vertex_linear_candidates':256,'successful_candidates':local_candidates,'witness_q_values':[qv[1],qv[2],qv[3]],'tetrahedral_parity_mask':parity_tetra,'repeated_parity_in_G':False,'plain_XOR_control':'associative product on same carrier, fails q and associator'},
 'rotation':{'block_and_vertex_permutation':p24,'path_cycle':path_cycle,'q_checks':N,'ordered_pair_lift_checks':N*N,'order_three_checks':N,'unlifted_section_failure_count':rotation_failures,'example':rotation_counterexample,'phase_correction_nonzero_count':sum(k),'linear_order_correction_mask':chi_mask,'rotation_adapted_gauge_nonzero_count':sum(adapt),'rotation_adapted_pair_checks':N*N}
}
print(json.dumps(res,indent=2))
