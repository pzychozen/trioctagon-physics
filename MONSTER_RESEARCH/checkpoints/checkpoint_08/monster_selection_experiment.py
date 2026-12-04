"""Checkpoint 06: exact classification with triadic/cube symmetry and locality.
Python 3.10+, standard library only. Run from extracted checkpoint directory:
    python monster_selection_experiment.py > monster_selection_results.json
The fixed code and geometry of checkpoints 01--05 are not modified.
C3/S3 are *declared* binary channel actions, not a discretization derived from
TriOctagon's continuous recurrence. See accompanying proof note.
"""
from collections import Counter, deque
from itertools import combinations, permutations, product
from math import factorial, prod
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parent
V = range(8)
AX = range(3)
I = range(24)
ALL = 255
ALL24 = (1 << 24)-1
CHECK = Counter()

def require(test, name):
    if not test:
        raise AssertionError(name)
    CHECK[name] += 1

def mask(vs): return sum(1 << v for v in vs)
def inds(w):
    while w:
        b = w & -w
        yield b.bit_length()-1
        w ^= b

def span(gs):
    s = {0}
    for g in gs:
        s |= {w ^ g for w in s}
    return frozenset(s)

def basis(gs):
    rows = {}
    for x in sorted(set(gs)):
        for p in sorted(rows):
            if (x >> p) & 1: x ^= rows[p]
        if x:
            p = (x & -x).bit_length()-1
            for q in rows:
                if (rows[q] >> p) & 1: rows[q] ^= x
            rows[p] = x
    return tuple(rows[p] for p in sorted(rows))

def rank(gs): return len(basis(gs))
def dist(c): return dict(sorted(Counter(w.bit_count() for w in c).items()))
def perm(w,p): return mask(p[i] for i in inds(w))
def permcode(c,p): return frozenset(perm(w,p) for w in c)
def orthog(a,b): return (a & b).bit_count() % 2 == 0
def pack(a,b,c): return a | (b << 8) | (c << 16)
def blocks(w): return (w & ALL, (w >> 8) & ALL, w >> 16)
def sigma(w):
    a,b,c=blocks(w); return a^b^c

def moving(c): return frozenset(pack(a,b,a^b) for a,b in product(c,repeat=2))
def turyn(c,d): return frozenset(pack(a^t,b^t,a^b^t) for a,b,t in product(c,c,d))
def turyn_basis(c,d):
    return tuple(pack(a,0,a) for a in basis(c))+tuple(pack(0,a,a) for a in basis(c))+tuple(pack(a,a,a) for a in basis(d))

def sign(p): return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))

def digest_words(c): return sha256(b''.join(x.to_bytes(3,'little') for x in sorted(c))).hexdigest()

def check_golay(c, name):
    b=basis(c)
    require(len(c)==4096 and len(b)==12 and span(b)==c,name+'_rank')
    require(all(orthog(x,y) for x,y in product(b,repeat=2)),name+'_self_duality')
    require(dist(c)=={0:1,8:759,12:2576,16:759,24:1},name+'_weight_distribution')

# 1. Build geometry first, including all stars and all paths of each sign.
# Retain the checkpoint-01 handedness convention in the 0/1 coordinate
# embedding: determinant sign sign(axis_order)*(-1)^parity(v). The later
# arc embedding x_j=1-2*v_j reverses the ambient orientation, so its raw
# determinant has the opposite sign. Both sign families are unchanged.
faces={mask(v for v in V if (v>>j)&1==b) for j in AX for b in (0,1)}
stars={mask(v for v in V if (v^u).bit_count()<=1) for u in V}
paths={1:set(),-1:set()}
for u,p in product(V,permutations(AX)):
    vs=[u]
    for j in p:vs.append(vs[-1]^(1<<j))
    require(vs[-1]==u^7,'path_is_antipodal')
    h=sign(p)*(-1)**u.bit_count()
    paths[h].add(mask(vs))
    require(sign(p[::-1])*(-1)**(u^7).bit_count()==h,'path_orientation_reversal')
Caff=span(faces)
Cstar=span(stars)
Dplus=span(paths[1])
Dminus=span(paths[-1])
T=mask(v for v in V if v.bit_count()%2==0)
geometry={'affine':Caff,'star':Cstar,'path+':Dplus,'path-':Dminus}
require(len(faces)==6 and len(stars)==8 and all(len(x)==12 for x in paths.values()),'geometry_counts')
for c in geometry.values():
    require(dist(c)=={0:1,4:14,8:1},'geometric_eight_code_weight_distribution')
    require(len(basis(c))==4 and all(orthog(a,b) for a,b in product(basis(c),repeat=2)),'geometric_eight_code_self_dual')
require(Dplus& Dminus=={0,T,T^ALL,ALL},'chiral_path_intersection')
require(Cstar&Dplus==Cstar&Dminus=={0,ALL},'star_path_complements')
require(T not in Cstar and T in Caff and T in Dplus and T in Dminus,'tetrahedral_support_selection')
# Cstar is the exact image of the cube closed-neighbourhood operator over F2.
Bcols=[mask(v for v in V if (u^v).bit_count()<=1) for u in V]
def lin(cols,w):
    y=0
    for i in inds(w): y^=cols[i]
    return y
require(all(lin(Bcols,x)==0 for x in Bcols) and rank(Bcols)==4,'cube_neighbourhood_square_zero_rank_four')

# 2. Independently enumerate all 30 labelled Type-II binary codes of length 8.
# A basis can be chosen as all-one + three independent weight-four words.
words4=[w for w in range(256) if w.bit_count()==4]
H=set(); triples=0
for a,b,c in combinations(words4,3):
    if not (orthog(a,b) and orthog(a,c) and orthog(b,c)):continue
    s=span((ALL,a,b,c))
    if len(s)!=16:continue
    triples+=1; H.add(s)
H=sorted(H,key=lambda c:tuple(sorted(c)))
require(triples==6720 and len(H)==30,'complete_binary_eight_code_census')
require(set(H)=={permcode(Caff,p) for p in permutations(V)},'binary_census_independent_relabelling_crosscheck')
# All ordered complementary pairs, and an actual enumeration of their 4096 words.
pairs=[(c,d) for c,d in product(H,repeat=2) if c&d=={0,ALL}]
require(len(pairs)==240 and all(sum(x==c for x,y in pairs)==8 for c in H),'all_complementary_pairs')
base_digests=set()
for c,d in pairs:
    g=turyn(c,d)
    check_golay(g,'untwisted_pair')
    require({sigma(w) for w in g}==d and frozenset(w for w in g if sigma(w)==0)==moving(c),'untwisted_fixed_moving_split')
    base_digests.add(digest_words(g))
require(len(base_digests)==240,'distinct_untwisted_binary_codes')

# 3. C3 decomposition: field of four elements with omega^2=omega+1.
# Multiplication table in polynomial bit representation 0,1,omega,omega^2.
MUL=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
PHI=(1,2,3)
CONJ=(0,1,3,2)
EVEN=(0,6,5,3)  # axis bits of the local triple; R: 6 -> 5 -> 3 -> 6
R=tuple(8*((i//8+1)%3)+i%8 for i in I)
J=tuple(8*([0,2,1][i//8])+i%8 for i in I)
for x,y in product(range(4),repeat=2):
    require(EVEN[x^y]==EVEN[x]^EVEN[y],'field_addition_local_triples')
    tr=MUL[x][CONJ[y]]^CONJ[MUL[x][CONJ[y]]]
    require((EVEN[x]&EVEN[y]).bit_count()%2==tr,'field_trace_is_local_binary_dot')
for x in range(4):
    r=mask((j+1)%3 for j in inds(EVEN[x]))
    j=mask([0,2,1][k] for k in inds(EVEN[x]))
    require(r==EVEN[MUL[2][x]] and j==EVEN[CONJ[x]],'C3_and_swap_field_action')
# Explicit support census for each untwisted Hermitian [8,4,4] code C_F4.
# A word is a+omega*b. Its support is the union of the supports of a,b.
for c in H:
    supports={a|b for a,b in product(c,repeat=2) if (a|b).bit_count()==4}
    require(supports=={w for w in c if w.bit_count()==4},'Hermitian_weight4_supports')
    require(all(any(w.bit_count()==4 and (w>>i)&1 and (w>>j)&1 for w in c) for i,j in combinations(V,2)),'weight4_supports_connect_all_coordinates')
    require(all((a|b).bit_count()%2==0 for a,b in product(c,repeat=2)),'Hermitian_even_weight')

# Enumerate every labelled phase twist of every C_F4 as a canonical RREF
# matrix, without enumerating the 256 words for every code. Diagonal phases
# preserve pivots, zero patterns, weights and Hermitian form. Normalize each
# pivot back to 1. The field of four elements has nonzero norm-one scalars.
phases=[(0,)+f for f in product(AX,repeat=7)]
require(len(phases)==2187,'relative_phase_field_count')
seen=set()
for c in H:
    rows=basis(c)
    piv=[(x&-x).bit_length()-1 for x in rows]
    require(all(((r>>p)&1)==(i==j) for i,r in enumerate(rows) for j,p in enumerate(piv)),'binary_RREF_before_twist')
    for f in phases:
        rr=tuple(sum(PHI[(f[j]-f[p])%3]<<(2*j) for j in inds(r)) for r,p in zip(rows,piv))
        require(rr not in seen,'Hermitian_phase_RREF_distinct')
        seen.add(rr)
# Completeness without a giant search: count all Hermitian self-dual spaces
# using the line double count, then exclude weight-two lines by inclusion-exclusion.
def mass(n):return prod(2**(2*j-1)+1 for j in range(1,n//2+1))
for n in (2,4,6,8):
    m=n//2
    ev=(4**n+(-2)**n)//2-1
    require(ev*mass(n-2)==(4**m-1)*mass(n),'Hermitian_mass_double_count')
terms=[factorial(8)//(factorial(8-2*k)*2**k*factorial(k))*3**k*mass(8-2*k) for k in range(5)]
no_weight2=sum((-1)**k*v for k,v in enumerate(terms))
require(no_weight2==len(seen)==65610,'Hermitian_extremal_phase_census_complete')
# All C3-invariant Golay codes follow from fixed/moving theorem and support
# exclusion. A D weight-four support colliding with H produces weight four.
# Verify the weight identity on all 16*256 decomposed words in one example.
exd=Dplus; exc=Cstar
for d,a,b in product(exd,exc,exc):
    h=a|b
    w=pack(a^d,b^d,a^b^d)
    require(w.bit_count()==3*d.bit_count()+2*h.bit_count()-4*(d&h).bit_count(),'mixed_weight_identity')
# Check every excluded binary pair has a concrete weight-four witness.
excluded=0
for c,d in product(H,repeat=2):
    if c&d=={0,ALL}:continue
    w=min((x for x in c&d if x not in (0,ALL)),default=0)
    require(w.bit_count()==4 and pack(w,0,0) in turyn(c,d),'noncomplementary_pair_weight4_witness')
    excluded+=1
c3count=len(pairs)*len(phases)
# Independent orbit-stabilizer check using ATLAS M24 centralizer and cycle type.
# M24 3B (cycle 3^8) has centralizer order 504; symmetric-group centralizer
# has size 3^8 * 8!. Use classical uniqueness of extended Golay code.
external_count=3**8*factorial(8)//504
require(c3count==external_count==524880,'ATLAS_fixed_code_count_crosscheck')

# 4. Full geometric symmetry selection, not assuming affine moving C.
# Proper rotations act on (axis,vertex) exactly as in checkpoint 01.
isos=[]
for p,m in product(permutations(AX),V):
    vp=tuple(sum(((v>>i)&1)<<p[i] for i in AX)^m for v in V)
    fp=tuple(8*p[i//8]+vp[i%8] for i in I)
    isos.append((sign(p)*(-1)**m.bit_count(),sign(p),vp,fp))
rot=[g for g in isos if g[0]==1]
require(len(isos)==48 and len(rot)==24 and len({g[3] for g in rot})==24,'cube_group_counts')
# The proper rotation action is regular on 24 incidences.
require(all(sum(g[3][i]==i for g in rot)==1 for i in I),'regular_cube_rotation_action')

def fixedcode(c,gs):return all(permcode(c,g[2])==c for g in gs)
rotH=[c for c in H if fixedcode(c,rot)]
allH=[c for c in H if fixedcode(c,isos)]
require(set(rotH)==set(geometry.values()),'all_rotation_invariant_Hamming_codes')
require(set(allH)=={Caff,Cstar},'all_reflection_invariant_Hamming_codes')
# Weight-four orbits; characterize independent geometric families.
left=set(words4); orbits=[]
while left:
    w=min(left); o={perm(w,g[2]) for g in rot};left-=o
    deg=sorted(sum((u^v).bit_count()==1 for v in inds(w)) for u in inds(w))
    if o==faces:name='square_faces'
    elif o==stars:name='vertex_stars'
    elif o==paths[1]:name='positive_paths'
    elif o==paths[-1]:name='negative_paths'
    elif o=={T,T^ALL}:name='tetrahedra'
    elif deg==[1,1,1,1]:name='parallel_diagonal_rectangles'
    else:name='two_edge_corner_plus_isolated'
    orbits.append({'name':name,'size':len(o),'representative_vertices':list(inds(w)),'weights':sorted(o)})
require(sorted(x['size'] for x in orbits)==[2,6,6,8,12,12,24],'all_four_vertex_geometric_orbits')
# In the phase-twisted family, spatial axis permutation acts on local F4
# values by a common nonzero scalar and, for odd p, conjugation. The scalar
# is irrelevant to H. Thus f_{g(v)} - sign(p) f_v must be independent of v.
def phase_ok(f,gs):return all(len({(f[g[2][v]]-g[1]*f[v])%3 for v in V})==1 for g in gs)
rotph=[f for f in phases if phase_ok(f,rot)]
allph=[f for f in phases if phase_ok(f,isos)]
require(set(rotph)=={tuple(k*(v.bit_count()%2)%3 for v in V) for k in AX},'all_rotation_compatible_relative_phases')
require(allph==[(0,)*8],'all_reflection_compatible_relative_phases')
rpairs=[(c,d) for c,d in pairs if c in rotH and d in rotH]
apairs=[(c,d) for c,d in pairs if c in allH and d in allH]
require(len(rpairs)==4 and len(apairs)==0,'rotation_and_reflection_pair_census')
require(set(rpairs)=={(Cstar,Dplus),(Cstar,Dminus),(Dplus,Cstar),(Dminus,Cstar)},'rotation_pairs_geometry_first')
# Full reflection of moving *support* (not full reflection symmetry of G)
# plus all rotations selects star as moving support, and either path chirality.
require(set((c,d) for c,d in rpairs if c in allH)=={(Cstar,Dplus),(Cstar,Dminus)},'reflection_even_moving_support_selection')

def twist(w,f):return mask(8*((i//8+f[i%8])%3)+i%8 for i in inds(w))

def name(c):return next(k for k,x in geometry.items() if x==c)
rotation_codes=[]
full_codes={}
for c,d in rpairs:
    g=turyn(c,d)
    for f in rotph:
        gg=frozenset(twist(w,f) for w in g)
        check_golay(gg,'rotation_candidate')
        for q in rot: require(permcode(gg,q[3])==gg,'rotation_candidate_direct_full_word_action')
        require(permcode(gg,R)==gg,'rotation_candidate_global_channel_cycle')
        require((permcode(gg,J)==gg)==(f==(0,)*8),'rotation_candidate_channel_swap')
        require(any(permcode(gg,q[3])!=gg for q in isos if q[0]==-1),'rotation_candidate_improper_symmetry_fails')
        rec={'moving':name(c),'fixed':name(d),'relative_phase':list(f),'sha256_words':digest_words(gg),'channel_swap':permcode(gg,J)==gg,'tetrahedron_dodecad':pack(T,T,T) in gg}
        full_codes[(name(c),name(d),tuple(f))]=gg
        rotation_codes.append(rec)
require(len({x['sha256_words'] for x in rotation_codes})==12,'twelve_distinct_rotation_codes')

# Two masks and symmetry closure, without a target weight fit. Choose a
# star and a chiral path from the actual geometric sets. Rotate the cube and
# permute the three channels. The orbits, not an arbitrary basis, generate.
S0=Bcols[0]
P0={h:min(paths[h]) for h in paths}
chan=[tuple(8*p[i//8]+i%8 for i in I) for p in permutations(AX)]
star_seed=pack(S0,S0,0)
star_orbit={perm(perm(star_seed,g[3]),p) for g,p in product(rot,chan)}
require(len(star_orbit)==24 and span(star_orbit)==moving(Cstar),'two_channel_star_orbit_generates_moving_sector')
# Independent operator route: use the exact integer L3 in native
# kernel_physics/dynamics.py (blob 4283c9929fa8b0df18234a23ea9adf4ebce98510),
# reduce its integer entries modulo two, and tensor with the cube
# closed-neighbourhood matrix B. This is a new binary carrier attachment,
# not a reduction of the full continuous/nonlinear native recurrence.
L3=((-2,1,1),(1,-2,1),(1,1,-2))
Pcols=[mask(i for i in AX if L3[i][j]%2) for j in AX]
require(Pcols==[6,5,3] and rank(Pcols)==2 and all(lin(Pcols,p)==p for p in Pcols),'native_integer_L3_binary_projection')
Tcols=[pack(*(Bcols[v] if L3[i][j]%2 else 0 for i in AX)) for j in AX for v in V]
require(set(Tcols)==star_orbit and rank(Tcols)==8 and all(lin(Tcols,t)==0 for t in Tcols),'native_L3_tensor_star_operator')
require(all(((Tcols[i]>>j)&1)==((Tcols[j]>>i)&1) for i,j in product(I,repeat=2)),'native_tensor_operator_symmetric')
for p in [g[3] for g in rot]+chan:
    require(all(perm(Tcols[i],p)==Tcols[p[i]] for i in I),'native_tensor_operator_covariance')
# Characterize ker(T): every difference of two blocks lies in Cstar,
# because ker(B)=im(B). Dimension 16 verifies the explicit listing.
kerT={pack(r^a,r^b,r) for r,a,b in product(range(256),Cstar,Cstar)}
require(len(kerT)==65536==2**(24-rank(Tcols)),'native_tensor_kernel_dimension')
for w in kerT:require(lin(Tcols,w)==0,'native_tensor_kernel_exact_enumeration')
seed_result=[]
for h,D in [(1,Dplus),(-1,Dminus)]:
    path_seed=pack(P0[h],P0[h],P0[h])
    path_orbit={perm(path_seed,g[3]) for g in rot}
    require(len(path_orbit)==12 and rank(path_orbit)==4,'three_channel_path_orbit_generates_fixed_sector')
    g=span(star_orbit|path_orbit)
    require(g==turyn(Cstar,D),'two_geometric_seed_closure_is_Golay')
    # Independent parity-check route: T w=0 and all chiral path masks
    # have even overlap with the block-XOR sigma(w). The paths span D,
    # so these checks mean sigma(w) lies in D^perp=D.
    from_checks={w for w in kerT if all(orthog(sigma(w),p) for p in paths[h])}
    require(from_checks==g,'native_local_plus_global_path_constraints_equal_Golay')
    seed_result.append({'handedness':h,'star_seed':star_seed,'path_seed':path_seed,'star_orbit_rank':rank(star_orbit),'path_orbit_rank':rank(path_orbit),'code_rank':rank(star_orbit|path_orbit)})
Gplus=turyn(Cstar,Dplus);Gminus=turyn(Cstar,Dminus)
require(pack(T,T,T) in Gplus and pack(T^ALL,T^ALL,T^ALL) in Gplus,'positive_branch_actual_dodecad_pair')
require(pack(T,T,T) in Gminus and pack(T^ALL,T^ALL,T^ALL) in Gminus,'negative_branch_actual_dodecad_pair')
# Mirroring a branch is not an operation inside that same code.
union=span(set(basis(Gplus))|set(basis(Gminus)))
inter=Gplus&Gminus
require(rank(union)==14 and rank(inter)==10,'mirror_union_and_intersection_ranks')
require(any(not orthog(a,b) for a,b in product(basis(union),repeat=2)),'both_handedness_union_not_self_orthogonal')
# Direct negative controls for same moving/fixed support.
require(dist(turyn(Cstar,Cstar)).get(4,0)==42,'star_star_failure')
require(dist(turyn(Dplus,Dplus)).get(4,0)==42,'path_path_failure')

# 5. Explicit equivalence to the preserved branch and natural M24 embedding.
source=ROOT/'monster_cube_results.json'
refdata=json.loads(source.read_text())
ref=next(x for x in refdata['branches'] if x['diagonal']==[0,7] and x['handedness']==-1)
oldD=frozenset(ref['D_words']);oldG=turyn(Caff,oldD)
check_golay(oldG,'checkpoint05_original')
require(pack(T,T,T) not in oldG,'old_tetrahedron_dodecad_absent')
transport=[]
for c,d in rpairs:
    # Test vertex permutations, not arbitrary 24! relabellings. Apply same
    # vertex relabel to every axis block, leaving global channel action intact.
    p=next(p for p in permutations(V) if permcode(Caff,p)==c and permcode(oldD,p)==d)
    fp=tuple(8*(i//8)+p[i%8] for i in I)
    require(permcode(oldG,fp)==turyn(c,d),'full_code_transport_from_checkpoint05')
    transport.append({'moving':name(c),'fixed':name(d),'vertex_permutation_old_to_new':list(p),'incidence_permutation_old_to_new':list(fp)})
# New codes preserve all 24 proper rotations, hence these are literal
# coordinate automorphisms of the Leech congruences (coordinate sums and
# common parity also preserved). Compute cycle type of regular action.
def cycles(p):
    left=set(range(len(p)));lens=[]
    while left:
        i=min(left);j=i;k=0
        while j in left:left.remove(j);j=p[j];k+=1
        require(j==i,'permutation_cycle_closure')
        lens.append(k)
    return tuple(sorted(lens))
cyct=Counter(cycles(g[3]) for g in rot)
require(cyct=={(1,)*24:1,(2,)*12:9,(3,)*8:8,(4,)*6:6},'regular_cube_action_cycle_types')

# 6. Local parity constraints on the actual spherical arc graph from CP04/05.
# Rebuild the oriented arcs from signed cross products, as in CP04, with
# integer operations. The geometry is unchanged by the new code choices.
faces3=list(product(AX,(1,-1)))
def xyz(v):return tuple(1-2*((v>>j)&1) for j in AX)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
fv={f:{v for v in V if xyz(v)[f[0]]==f[1]} for f in faces3}
arc={}
for f,g in product(faces3,repeat=2):
    if f[0]==g[0]:continue
    u,v=sorted(fv[f]&fv[g])
    det=cross(xyz(u),xyz(v))[g[0]]*g[1]
    require(det!=0,'arc_orientation_nonzero')
    if det<0:u,v=v,u
    arc[8*g[0]+u]=(u,v)
E={(i,j) for i,j in combinations(I,2) if arc[i][0]==arc[j][0] or arc[i]==arc[j][::-1]}
adj=[set() for i in I]
for i,j in E:adj[i].add(j);adj[j].add(i)
require(len(arc)==24 and len(set(arc.values()))==24 and len(E)==36 and all(len(a)==3 for a in adj),'retained_truncated_cube_graph')
for g in rot:require({tuple(sorted((g[3][i],g[3][j]))) for i,j in E}==E,'proper_rotations_preserve_arc_graph')
distance=[]
for i in I:
    d={i:0};q=deque([i])
    while q:
        v=q.popleft()
        for u in sorted(adj[v]):
            if u not in d:d[u]=d[v]+1;q.append(u)
    require(len(d)==24 and max(d.values())==6,'arc_graph_connected_diameter_six')
    distance.append(d)
balls=[[mask(i for i in I if d[i]<=r) for d in distance] for r in range(7)]
require(all(len({b.bit_count() for b in bb})==1 for bb in balls),'arc_graph_equal_ball_sizes')
# For arbitrary local *predicates* on fixed support B, the most restrictive
# accepted local patterns consistent with all G words are its projection on B. Since linear,
# its annihilator is exactly the restriction of dual words supported on B.
# Thus the intersection of these most restrictive constraints is (span checks)^perp.
def local(g):
    rows=[]; sets=[]
    for r,bb in enumerate(balls):
        ck={w for w in g if w and any(w&~b==0 for b in bb)}
        sets.append(ck)
        rk=rank(ck)
        rows.append({'radius':r,'labels_per_ball':bb[0].bit_count(),'nonzero_supported_dual_words':len(ck),'check_rank':rk,'accepted_global_patterns':2**(24-rk)})
    return rows,sets
loc=[]
old_loc,old_sets=local(oldG)
require([x['check_rank'] for x in old_loc]==[0,0,0,12,12,12,12],'original_branch_locality_rank_profile')
for k,gg in full_codes.items():
    rows,sets=local(gg)
    if k[0]=='star':
        require([x['check_rank'] for x in rows]==[0,0,0,8,12,12,12],'star_moving_locality_rank_profile')
        require(sets[3]=={twist(w,k[2]) for w in star_orbit},'radius3_supported_checks_exactly_star_orbit')
        require(span(sets[3])==frozenset(twist(w,k[2]) for w in moving(Cstar)),'radius3_recovers_moving_sector_only')
    loc.append({'moving':k[0],'fixed':k[1],'relative_phase':list(k[2]),'radii':rows})
# Untwisted opposite handedness gives literally identical radius <=3
# projections, not just equal ranks. At radius 4 full checks separate them.
plusrows,plussets=local(Gplus);minusrows,minussets=local(Gminus)
require(plussets[:4]==minussets[:4] and plussets[4]!=minussets[4],'opposite_chiralities_same_local_checks_through_radius3')
# Direct projection comparison (no duality assumption in this finite check).
for r in range(5):
    eq=[{w&b for w in Gplus}=={w&b for w in Gminus} for b in balls[r]]
    require(all(eq)==(r<=3),'direct_chiral_local_projection_comparison')
# Independent local rank formula, using actual projected word-set cardinality.
for g in (oldG,Gplus,Gminus):
    for bb in balls:
        for b in bb:
            n=b.bit_count()
            s={w for w in g if w&~b==0}
            require(len({w&b for w in g})*len(s)==2**n,'projection_dual_cardinality')

result={
    'scope':'Exact conditional code-selection and locality theorems, not a native TriOctagon-to-Monster derivation. The new rotation-invariant codes are explicit relabellings of the classical Golay code.',
    'input_checkpoint_01_sha256':sha256(source.read_bytes()).hexdigest(),
    'geometric_codes':{k:{'words':sorted(v),'basis':list(basis(v)),'proper_rotation_stabilizer':sum(permcode(v,g[2])==v for g in rot),'full_isometry_stabilizer':sum(permcode(v,g[2])==v for g in isos)} for k,v in geometry.items()},
    'geometry_masks':{'stars':sorted(stars),'positive_paths':sorted(paths[1]),'negative_paths':sorted(paths[-1]),'parity_tetrahedron':T,'face_masks':sorted(faces)},
    'four_vertex_orbits':orbits,
    'binary_census':{'basis_triples':triples,'labelled_TypeII_eight_codes':len(H),'ordered_complementary_pairs':len(pairs),'excluded_pairs':excluded,'all_untwisted_codewords_checked':len(pairs)*4096},
    'Hermitian_census':{'mass_length8':mass(8),'weight2_inclusion_exclusion_unsigned_terms':terms,'minimum4_code_count':no_weight2,'distinct_constructed_RREFs':len(seen),'relative_phase_count':len(phases),'C3_invariant_Golay_codes':c3count,'S3_invariant_Golay_codes':len(pairs),'external_ATLAS_count':external_count},
    'rotation_selection':{'proper_rotation_invariant_C3_codes':len(rotation_codes),'proper_rotation_invariant_S3_codes':sum(x['channel_swap'] for x in rotation_codes),'full_isometry_invariant_C3_codes':0,'codes':rotation_codes,'relative_phases':rotph,'seeds':seed_result,'new_dodecad_pair':[pack(T,T,T),pack(T^ALL,T^ALL,T^ALL)],'mirror_union_rank':rank(union),'mirror_intersection_rank':rank(inter),'mirror_union_weight_distribution':dist(union),'old_proper_rotation_count':sum(permcode(oldG,g[3])==oldG for g in rot)},
    'native_linear_operator':{'source_blob':'4283c9929fa8b0df18234a23ea9adf4ebce98510','integer_L3':L3,'binary_L3_columns':Pcols,'cube_closed_neighbourhood_columns':Bcols,'tensor_columns':Tcols,'tensor_rank':rank(Tcols),'tensor_kernel_size':len(kerT),'tensor_image_size':2**rank(Tcols),'tensor_square_zero':True,'binary_carrier_is_new_adoption':True},
    'transport':transport,
    'regular_cube_rotation_cycle_types':{' '.join(map(str,k)):v for k,v in sorted(cyct.items())},
    'locality':{'graph_edges':[list(e) for e in sorted(E)],'old':old_loc,'new_codes':loc,'new_untwisted_positive_radius3_supported_checks':sorted(plussets[3]),'new_untwisted_negative_radius3_supported_checks':sorted(minussets[3]),'untwisted_mirror_projections_identical_at_radii_0_to_3':True},
    'checks':dict(sorted(CHECK.items())),
}
print(json.dumps(result,indent=2,sort_keys=True))
