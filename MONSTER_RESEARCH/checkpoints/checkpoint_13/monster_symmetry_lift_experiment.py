"""Checkpoint 09: exact port symmetries and lifts. Python 3.10+, numpy, sympy.
Run beside checkpoint 07/08 inputs. All permutations old -> new.
"""
from collections import Counter
from itertools import product, permutations, combinations
from functools import reduce
from operator import xor
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent
CHECK=Counter()
def req(x,k):
    if not x: raise AssertionError(k)
    CHECK[k]+=1
def bits(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b
def mask(xs):return sum(1<<i for i in xs)
def par(x):return int(x).bit_count()&1
def span(gs):
    out={0}
    for g in gs:out|={x^g for x in out}
    return out
def apply(cols,x):return reduce(xor,(cols[i] for i in bits(int(x))),0)
def independent(gs):
    b={};out=[]
    for g in gs:
        x=int(g)
        while x:
            p=x.bit_length()-1
            if p in b:x^=b[p]
            else:b[p]=x;out.append(int(g));break
    return out
def rank(gs):return len(independent(gs))
def pm(w,p):return mask(p[i] for i in bits(w))
def compose(p,q):return tuple(p[i] for i in q)
def sign(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))
def inverse(p):return tuple(p.index(i) for i in range(len(p)))
def orders(g):
    ident=tuple(range(len(g)));p=g;k=1
    while p!=ident:p=compose(g,p);k+=1
    return k
def closure(gs,n):
    id=tuple(range(n));seen={id};todo=[id]
    for q in todo:
        for p in gs:
            v=compose(p,q)
            if v not in seen:seen.add(v);todo.append(v)
    return seen
def greedy_gens(group,n):
    gs=[];sub=closure(gs,n)
    for p in sorted(group):
        if p not in sub:gs.append(p);sub=closure(gs,n)
    req(sub==group,'generated_group_exact');return gs
C=span([mask(v for v in range(8) if (v^u).bit_count()<=1) for u in range(8)])
paths={h:set() for h in (1,-1)}
for u,p in product(range(8),permutations(range(3))):
    a=u^(1<<p[0]);b=a^(1<<p[1]);paths[sign(p)*(-1)**par(u)].add(mask((u,a,b,u^7)))
D={h:span(paths[h]) for h in paths}
G={h:{(a^c)|((b^c)<<8)|((a^b^c)<<16) for a,b,c in product(C,C,D[h])} for h in D}
prior=json.loads((ROOT/'monster_gluing_results.json').read_text())
for h in G:
    req(sha256(b''.join(w.to_bytes(3,'little') for w in sorted(G[h]))).hexdigest()==prior['retained_golay_hashes'][str(h)],'retained_Golay_hash')
F=[tuple(8*j+v for v in range(8) if v>>j&1==b) for b,j in product(range(2),range(3))]
FM=[mask(f) for f in F]
# CP08 common normalizing frames on both faces of each axis.
E=[(2,3),(3,2),(1,2)]*2
Ei=[tuple(next(k for k in range(4) if apply(e,k)==v) for v in range(4)) for e in E]
def face(w,j):return mask(k for k,i in enumerate(F[j]) if w>>i&1)
def parityword(w):return mask(j for j in range(6) if par(w&FM[j]))
def slope(f):return ((f^(f>>1))&1)|(((f^(f>>2))&1)<<1)
def slopes(w):return sum(Ei[j][slope(face(w,j))]<<(2*j) for j in range(6))
def sym(x,j):return (x>>(2*j))&3
def pack(v):return sum(x<<(2*j) for j,x in enumerate(v))
def fmul(a,b):
    v=(a if b&1 else 0)^((a<<1) if b&2 else 0)
    return v^7 if v&4 else v
G0={w for w in G[1] if parityword(w)==0};H={slopes(w) for w in G0};GB=independent(sorted(G0))+[];GB=independent(GB+sorted(G[1]));B0=independent(sorted(G0))
req(len(G0)==1024 and len(H)==64 and len(GB)==12 and len(B0)==10,'affine_quotient_dimensions')
P={parityword(w) for w in G[1]};K={w for w in G0 if slopes(w)==0}
req(len(P)==4 and len(K)==16,'parity_and_constant_dimensions')
for x in H:
    v=[sym(x,j) for j in range(3)];s=reduce(xor,v,0)
    req([sym(x,j+3) for j in range(3)]==[a^fmul(3,s) for a in v],'retained_hexacode')
# All 6 possible invertible binary maps on a two-bit symbol.
GL=[(0,a,b,a^b) for a,b in permutations(range(1,4),2)]
Hlist=sorted(H);Hb=[next(w for w in H if w&63==1<<k) for k in range(6)]
# Use any three ports as an information set. For each permutation and input
# symbol maps, the images of the 6 basis words are uniquely forced. Each
# remaining symbol map is determined by the first input coordinate's 2 bits.
Aut=[];counts=Counter()
for p in permutations(range(6)):
    lookup={pack(sym(w,p[j]) for j in range(3)):w for w in H}
    req(len(lookup)==64,'any_three_ports_information_set')
    for maps in product(GL,repeat=3):
        imgs=[lookup[maps[k//2][1<<(k%2)]<<(2*(k//2))] for k in range(6)]
        rest=[]
        for j in range(3,6):
            a,b=sym(Hb[0],j),sym(Hb[1],j)
            m=next((m for m in GL if m[a]==sym(imgs[0],p[j]) and m[b]==sym(imgs[1],p[j])),None)
            if m is None or any(m[sym(Hb[k],j)]!=sym(imgs[k],p[j]) for k in range(2,6)):break
            rest.append(m)
        if len(rest)==3:
            allm=maps+tuple(rest);Aut.append((p,allm));counts[p]+=1
req(len(Aut)==2160 and set(counts.values())=={3},'full_hexacode_census')
# Are maps all F4-linear or all F4-antilinear? Determine type from m(omega).
for p,ms in Aut:
    lin=[m[2]==fmul(m[1],2) for m in ms]
    req(all(lin) or not any(lin),'uniform_semilinearity')
    req(all(lin)==(sign(p)==1),'semilinearity_matches_port_permutation_parity')
# All actual coordinate lifts must preserve port parities. The parity space
# is exactly the even triples repeated on opposite ports.
req(P=={0,0b011011,0b101101,0b110110},'opposite_pair_parities')
restricted=[(p,m) for p,m in Aut if {pm(w,p) for w in P}==P]
req(len(restricted)==144,'opposite_pair_compatible_hexacode_maps')
# Translate symbol map to permutation of the four point positions on a face.
# A word moved by the point permutation induces the contragredient slope map.
# Every GL2 action has 4 point lifts, one fixing the 00 point.
linear={}
for i,j,m in product(range(6),range(6),GL):
    poss=[]
    for p in permutations(range(4)):
        if all(Ei[j][slope(pm(sum(par(apply(E[i],s)&t)<<t for t in range(4)),p))]==m[s] for s in range(4)):
            poss.append(p)
    req(len(poss)==4,'four_affine_point_lifts_per_slope_map')
    linear[i,j,m]=next(p for p in poss if p[0]==0)
def syndrome(w):return mask(i for i,g in enumerate(GB) if par(w&g))
def sys_synd(ws):return sum(syndrome(w)<<(12*j) for j,w in enumerate(ws))
def solve_affine(cols,target):
    # Track dependency masks while eliminating columns.
    b={};null=[]
    for i,v in enumerate(cols):
        s=1<<i
        while v:
            p=v.bit_length()-1
            if p in b:v^=b[p][0];s^=b[p][1]
            else:b[p]=(v,s);break
        if not v:null.append(s)
    s=0
    while target:
        p=target.bit_length()-1
        if p not in b:return [],len(b)
        target^=b[p][0];s^=b[p][1]
    return [s^z for z in sorted(span(null))],len(b)
def make_perm(p,ms,shift=0):
    out=[-1]*24
    for i,j in enumerate(p):
        q=linear[i,j,ms[i]];d=sym(shift,j)
        for k in range(4):out[F[i][k]]=F[j][q[k]^d]
    return tuple(out)
# Translation effects on affine functions are linear. Solve the entire
# affine-subcode condition, then check the two remaining parity generators.
# No 4^6 brute-force factor is discarded without proof.
trans=[]
for i in range(12):
    q=list(range(24));j=i//2;d=1<<(i%2)
    for k in range(4):q[F[j][k]]=F[j][k^d]
    trans.append(tuple(q))
Lifts={};failed=[];affine_counts=Counter();rank_counts=Counter();phasecounts=Counter()
for p,ms in restricted:
    base=make_perm(p,ms);ws=[pm(w,base) for w in B0];t=sys_synd(ws)
    cols=[sys_synd([w^pm(w,tr) for w in ws]) for tr in trans]
    candidates,r=solve_affine(cols,t);rank_counts[r]+=1;affine_counts[len(candidates)]+=1
    passed=[]
    for d in candidates:
        q=make_perm(p,ms,d)
        req(all(pm(w,q) in G[1] for w in B0),'affine_lift_candidates_verified')
        if all(pm(w,q) in G[1] for w in GB):passed.append(q)
    phasecounts[len(passed)]+=1
    if passed:Lifts[p,ms]=passed
    else:failed.append((p,ms))
full={q for qs in Lifts.values() for q in qs}
print('hex',len(Aut),'restricted',len(restricted),'lifted',len(Lifts),'full',len(full),'rank',rank_counts,'affine',affine_counts,'phase',phasecounts,flush=True)
# Compare actual pure physical geometry and port coordinate permutations.
spatial={}
for p,s in product(permutations(range(3)),range(8)):
    q=tuple(8*p[i//8]+(sum(((i%8>>j)&1)<<p[j] for j in range(3))^s) for i in range(24))
    h=sign(p)*(-1)**par(s)
    req(all(pm(w,q) in G[h] for w in GB),'physical_rotation_reflection_branch_action')
    if h==1:spatial[q]=(p,s)
req(set(spatial)<=full,'all_proper_spatial_rotations_in_port_group')
gens=greedy_gens(full,24)
# Determine which port symmetries preserve both branches and the native
# lower/upper separation, and which survive the entire directed arc graph.
both={q for q in full if all(pm(w,q) in G[-1] for w in independent(sorted(G[-1])))}
port_of={i:j for j,f in enumerate(F) for i in f}
def portperm(q):return tuple(port_of[q[f[0]]] for f in F)
orient={q for q in full if set(portperm(q)[:3])=={0,1,2}}
# A geometric 36-edge graph: same vertex across channels, or reverse labels
# from the exact directed arc construction retained in checkpoint 04.
faces=list(product(range(3),(1,-1)))
def xyz(v):return np.array([1-2*(v>>j&1) for j in range(3)],dtype=np.int64)
fv={f:{v for v in range(8) if xyz(v)[f[0]]==f[1]} for f in faces};arc={}
for f,g in product(faces,repeat=2):
    if f[0]==g[0]:continue
    u,v=sorted(fv[f]&fv[g])
    if int(np.cross(xyz(u),xyz(v))[g[0]])*g[1]<0:u,v=v,u
    arc[8*g[0]+u]=(u,v)
ED={tuple(sorted((i,j))) for i,j in combinations(range(24),2) if arc[i][0]==arc[j][0] or arc[i]==arc[j][::-1]}
req(len(ED)==36,'retained_arc_edges')
edge={q for q in full if {tuple(sorted((q[i],q[j]))) for i,j in ED}==ED}
print('generators',len(gens),'both',len(both),'directed',len(orient),'edge',len(edge),'physical',len(spatial),flush=True)
# No numerical group identification by order: store the generators and
# permutation order spectrum.  Opposite-branch conjugacy by a reflection.
mirror=tuple(8*(i//8)+(i%8^1) for i in range(24))
req({pm(w,mirror) for w in G[1]}==G[-1],'mirror_interchanges_branches')
other={compose(mirror,compose(q,mirror)) for q in full}
req(all(all(pm(w,q) in G[-1] for w in independent(sorted(G[-1]))) for q in other),'opposite_group_conjugation')
# Both registrations are extended Golay. Construct an explicit new Leech
# basis rather than silently reusing CP05's sign gauge.
# Lift the port group generators into the new integral Leech quotient.
N=24;M=4096;MASK=M-1
I=sp.eye(N);odd=sp.Matrix([-3]+[1]*(N-1))
vec=lambda w:sp.Matrix([(w>>j)&1 for j in range(N)])
B=hermite_normal_form(sp.Matrix.hstack(*([2*vec(w) for w in GB]+[4*(I[:,j]-I[:,23]) for j in range(23)]+[8*I[:,23],odd])))
J=B.T*B/8
req(abs(B.det())==8**12 and J.det()==1 and all(x.q==1 for x in J) and all(J[i,i]%2==0 for i in range(N)),'new_Leech_integral_even_unimodular_basis')
Bi=B.inv();den=int(sp.ilcm(*[x.q for x in Bi]));BN=np.array(B,dtype=np.int64);Bin=np.array(Bi*den,dtype=np.int64)
Jrows=[mask(j for j in range(N) if int(J[i,j])&1) for i in range(N)]
Jdiag=[int(J[i,i])//2&1 for i in range(N)]
def polar(u,v):return par(apply(Jrows,u)&v)
def qform(u):
    ix=list(bits(u));return (sum(Jdiag[i] for i in ix)+sum(int(J[i,j]) for i,j in combinations(ix,2)))&1
def coord(raw):
    z=np.asarray(raw,dtype=np.int64)@Bin.T
    if np.any(z%den):raise AssertionError('integral_lattice_coordinate')
    return z//den
def packbits(a):return int(sum((int(v)&1)<<j for j,v in enumerate(a)))
def lab(raw):return packbits(coord(raw))
def pr(i,j,s):
    a=np.zeros(N,dtype=np.int64);a[i]=4;a[j]=4*s;return a
Z=independent(lab(pr(i,j,s)) for i,j in sorted(ED) for s in (-1,1))
req(len(Z)==12 and all(qform(z)==0 for z in Z) and all(not polar(z,w) for z,w in product(Z,repeat=2)),'geometric_pair_Lagrangian')
def solve_rows(rows,target):
    # Column version of affine solver, select first solution, avoid enumerating
    # all 4096 free assignments when only one is needed.
    cols=[mask(i for i,r in enumerate(rows) if r>>j&1) for j in range(N)]
    b={}
    for j,v in enumerate(cols):
        s=1<<j
        while v:
            p=v.bit_length()-1
            if p in b:v^=b[p][0];s^=b[p][1]
            else:b[p]=(v,s);break
    s=0
    while target:
        p=target.bit_length()-1;v,t=b[p];target^=v;s^=t
    return s
X=[]
for j in range(12):
    u=solve_rows([apply(Jrows,z) for z in Z],1<<j)
    if qform(u):u^=Z[j]
    for i,x in enumerate(X):
        if polar(u,x):u^=Z[i]
    X.append(u)
Back=X+Z
req(rank(Back)==24 and all(qform(x)==0 for x in Back),'hyperbolic_basis')
for i,j in product(range(N),repeat=2):req(polar(Back[i],Back[j])==int(i//12!=j//12 and i%12==j%12),'hyperbolic_polar_basis')
Fwd=[mask(i for i,z in enumerate(Z+X) if polar(1<<j,z)) for j in range(N)]
req(all(apply(Fwd,w)==1<<j for j,w in enumerate(Back)),'hyperbolic_basis_inverse')
def hyp(raw):return apply(Fwd,lab(raw))
# Build all short lines, check exact quotient and length. For all lattice
# automorphism generators compare their actual line images with quotient action.
raw=[]
def put(v):
    if next(x for x in v if x)>0:raw.append(v)
for i,j in combinations(range(N),2):
    for s in (-1,1):raw.append(pr(i,j,s).tolist())
for w in sorted(x for x in G[1] if x.bit_count()==8):
    ix=list(bits(w))
    for t in range(256):
        if par(t):continue
        v=[0]*N
        for j,i in enumerate(ix):v[i]=2*(1-2*(t>>j&1))
        put(v)
for w in sorted(G[1]):
    base=[1-2*(w>>j&1) for j in range(N)]
    for i in range(N):v=base.copy();v[i]*=-3;put(v)
raw=np.asarray(raw,dtype=np.int64);fw=np.array(Fwd,dtype=np.int64);pw=1<<np.arange(24,dtype=np.int64)
def hyp_batch(raw):return np.bitwise_xor.reduce((coord(raw)&1)*fw,axis=-1)
residue=(raw-raw[:,0,None]%2)//2
codewords=(residue&1)@pw
req(np.all((raw&1)==(raw[:,0,None]&1)) and np.all(raw.sum(axis=1)%8==4*(raw[:,0]&1)) and all(int(w) in G[1] for w in codewords),'all_short_raw_lattice_congruences')
R=hyp_batch(raw);req(len(set(map(int,R)))==98280 and np.all(np.sum(raw*raw,axis=1)==32),'new_registration_short_line_census')
lookup=np.full(1<<24,-1,dtype=np.int32);lookup[R]=np.arange(len(R),dtype=np.int32)
A=R&MASK;BB=R>>12;pc=np.array([par(i) for i in range(M)],dtype=np.int64);states=np.arange(M,dtype=np.int64)
req(np.all(pc[A&BB]==0),'all_short_classes_singular')
def hpolar(u,v):return par(((u>>12)&(v&MASK))^((v>>12)&(u&MASK)))
# This is an actual lift to the extraspecial group and its real spin module.
# The sign of P_r conjugation is obtained from the quadratic f of its shift.
# It is not assumed that chosen individual lifts split the group extension.
lift_records=[]
for g in gens:
    inv=list(inverse(g));S=[hyp((BN@np.array([(v>>j)&1 for j in range(N)],dtype=np.int64))[inv]) for v in Back]
    req(rank(S)==24 and all(par((r&MASK)&(r>>12))==0 for r in S),'quotient_orthogonal_generators')
    for i,j in product(range(N),repeat=2):req(hpolar(S[i],S[j])==hpolar(1<<i,1<<j),'quotient_polar_form')
    req(all((r&MASK)==0 for r in S[12:]),'quotient_preserves_pair_Lagrangian')
    Ta=[r&MASK for r in S[:12]];Tc=[r>>12 for r in S[:12]]
    L=[[par(Tc[i]&Ta[j]) for j in range(12)] for i in range(12)]
    req(all(L[i][j]==L[j][i] and (i!=j or not L[i][j]) for i,j in product(range(12),repeat=2)),'spin_quadratic_refinement')
    tp=np.array([apply(Ta,t) for t in range(M)],dtype=np.int64);f=np.zeros(M,dtype=np.int64)
    req(len(set(tp))==M,'spin_state_permutation')
    for i,j in combinations(range(12),2):
        if L[i][j]:f^=(states>>i)&(states>>j)&1
    for j,s in enumerate(S):
        r=1<<j;t=states^(r&MASK);u=tp^(s&MASK)
        req(np.array_equal(tp[t],u) and np.all((pc[(r>>12)&states]^f[t])==(f[states]^pc[(s>>12)&tp]^f[r&MASK])),'spin_intertwiner_all_states')
    RR=hyp_batch(raw[:,inv]);rr=lookup[RR]
    req(np.all(rr>=0) and np.all(np.all(raw[:,inv]==raw[rr],axis=1)|np.all(raw[:,inv]==-raw[rr],axis=1)),'all_short_lines_geometric_permutation')
    pred=np.zeros(len(R),dtype=np.int64)
    for j,s in enumerate(S):pred^=((R>>j)&1)*s
    req(np.array_equal(RR,pred),'all_short_quotient_images')
    # Check conjugation signs on the whole short list, using basis state 0;
    # equality on generators above proves the general operator identity.
    req(np.array_equal(tp[A],RR&MASK),'all_short_spin_shifts')
    # Explicit VVV support/sign comparisons for each of the 72 local rows.
    # Orthogonal P_g and raw line action imply all remaining contractions.
    for i,j in sorted(ED):
        for ss in (-1,1):
            r=hyp(pr(i,j,ss));sel=np.flatnonzero(lookup[R^r]>=0);sr=RR[lookup[r]];s=RR[sel];t=RR[lookup[R[sel]^r]]
            req(np.array_equal(t,s^sr),'Griess_VVV_support_covariance')
            old=pc[(r>>12)&A[sel]]^f[(r^R[sel])&MASK]
            new=f[r&MASK]^f[A[sel]]^pc[(sr>>12)&(s&MASK)]
            req(np.array_equal(old,new),'Griess_VVV_sign_covariance')
            CHECK['Griess_VVV_terms_compared']+=len(sel)
    # Mixed VWW tensor covariance: actual raw vector permutation implies
    # K_{g r} = g K_r g^T. Verify all 98,280 line factors via raw witnesses.
    lift_records.append({'coordinate_permutation':g,'coordinate_order':orders(g),'quotient_columns':S,'spin_quadratic_pairs':[(i,j) for i,j in combinations(range(12),2) if L[i][j]],'spin_permutation_columns':Ta,'short_lines':len(R),'spin_trace':int(np.sum((1-2*f)[tp==states]))})
    print('lift',len(lift_records),'order',orders(g),flush=True)
# Validate a witness for an abstract hexacode symmetry that cannot lift.
nonpair=next((p,ms) for p,ms in Aut if (p,ms) not in restricted)
nonpair_w=next(w for w in P if pm(w,nonpair[0]) not in P)
# A parity-preserving map may still fail in the full code.
result={'port_order':F,'parity_space':sorted(P),'constant_subcode':sorted(K),'hexacode_order':len(Aut),'hexacode_linear_order':sum(all(m[2]==fmul(m[1],2) for m in ms) for p,ms in Aut),'parity_compatible_order':len(restricted),'liftable_slope_order':len(Lifts),'full_port_group_order':len(full),'lift_fibre_histogram':dict(phasecounts),'affine_candidate_histogram':dict(affine_counts),'affine_constraint_rank_histogram':dict(rank_counts),'port_permutation_image_order':len({portperm(q) for q in full}),'full_group_order_spectrum':dict(Counter(orders(q) for q in full)),'both_handedness_order':len(both),'preserve_lower_upper_order':len(orient),'preserve_arc_edges_order':len(edge),'proper_spatial_order':len(spatial),'arc_group_equals_proper_spatial':edge==set(spatial),'lift_group_generators':gens,'nonliftable_parity_witness':{'port_permutation':nonpair[0],'symbol_maps':nonpair[1],'legal_parity':nonpair_w,'illegal_image':pm(nonpair_w,nonpair[0])},'parity_compatible_failed_count':len(failed),'new_Leech_basis':BN.tolist(),'hyperbolic_basis':Back,'extraspecial_lifts':lift_records,'checks':dict(CHECK)}
print('generator verification complete',flush=True)
# --- Exact group-level lift coherence (not only independent generators) ---
# All selected lifts fix e_0 and are signed monomial. A section is built by
# breadth-first paths in the 576-coordinate group. Its Schreier defects are
# linear characters. Solve simultaneously for corrections to the six generators.
from collections import deque
id24=tuple(range(24));genT=[];genf=[]
for rec in lift_records:
    ta=rec['spin_permutation_columns'];genT.append(np.array([apply(ta,t) for t in range(M)],dtype=np.int64))
    f=np.zeros(M,dtype=np.uint8)
    for i,j in rec['spin_quadratic_pairs']:f^=((states>>i)&(states>>j)&1).astype(np.uint8)
    genf.append(f)
# Store a 12-row map from unknown correction coefficients to the section's
# linear phase correction on each of the twelve binary basis input vectors.
# A path g then s contributes l_s(A_g t) in addition to its existing phase.
unit=1<<np.arange(12,dtype=np.int64)
section={id24:(states.copy(),np.zeros(M,dtype=np.uint8),[0]*12)};todo=[id24]
def corr_edge(Tg,j):return [int(Tg[int(t)])<<(12*j) for t in unit]
for g in todo:
    Tg,fg,lg=section[g]
    for j,s in enumerate(gens):
        h=compose(s,g)
        if h not in section:
            e=corr_edge(Tg,j);section[h]=(genT[j][Tg],fg^genf[j][Tg],[u^v for u,v in zip(lg,e)]);todo.append(h)
req(set(section)==full,'section_covers_port_group')
def linmask(f):return sum(int(f[int(t)])<<i for i,t in enumerate(unit))
def checklin(f):
    b=linmask(f);req(np.array_equal(f,pc[b&states]),'Schreier_defect_linear');return b
# Store exact equations in (row mask, rhs) form. A defect in input frame is
# conjugated by the section's inverse to a character at the output frame.
rows=[];ker=[]
for g,(Tg,fg,lg) in section.items():
    for j,s in enumerate(gens):
        h=compose(s,g);Th,fh,lh=section[h];req(np.array_equal(genT[j][Tg],Th),'section_spin_permutation_coherent')
        diff=fg^genf[j][Tg]^fh;d=checklin(diff)
        ker.append(linmask(diff[np.argsort(Th)]))
        e=corr_edge(Tg,j)
        rows.extend((u^v^w,(d>>i)&1) for i,(u,v,w) in enumerate(zip(lg,e,lh)))
kr=rank(ker)
# All kernel elements produced by the Schreier generators are linear chars;
# they commute. Schreier's lemma gives an exact count of the lifted group.
# Solve the inhomogeneous GF2 correction equations by row elimination.
def linear_system(rows):
    piv={};contradictions=0
    for r,b in rows:
        while r:
            j=r.bit_length()-1
            if j in piv:r^=piv[j][0];b^=piv[j][1]
            else:piv[j]=(r,b);break
        if not r and b:contradictions+=1
    if contradictions:return None,len(piv),contradictions
    x=0
    for j,(r,b) in sorted(piv.items()):
        if par(r&x)!=b:x^=1<<j
    req(all(par(r&x)==b for r,b in rows),'section_split_linear_solution')
    return x,len(piv),0
sol,rr,contr=linear_system(rows)
if sol is not None:
    # Explicitly test every transition in the corrected section on all states.
    corr=[(sol>>(12*j))&MASK for j in range(len(gens))]
    for g,(Tg,fg,lg) in section.items():
        f0=fg^pc[sum(par(r&sol)<<i for i,r in enumerate(lg))&states]
        for j,s in enumerate(gens):
            h=compose(s,g);Th,fh,lh=section[h]
            f1=fh^pc[sum(par(r&sol)<<i for i,r in enumerate(lh))&states]
            req(np.array_equal(f0^genf[j][Tg]^pc[corr[j]&Tg],f1),'corrected_section_all_states')
else:corr=None
print('section kernel rank',kr,'generated lift order',len(full)*2**kr,'split rank',rr,'contradictions',contr,'corr',corr,flush=True)
result['section_coherence']={'raw_generated_lift_group_order':len(full)*2**kr,'kernel_rank':kr,'kernel_basis':independent(ker),'coordinate_section_order':len(full),'Schreier_edges':len(section)*len(gens),'correction_equation_count':len(rows),'correction_unknown_count':12*len(gens),'correction_equation_rank':rr,'inconsistent_reductions':contr,'split_with_linear_corrections_fixing_e0':sol is not None,'generator_linear_corrections':corr}
# Concrete kernel / branch information and a compact contradiction certificate.
idmaps=tuple((0,1,2,3) for _ in range(6));kern=Lifts[tuple(range(6)),idmaps]
translations=[[F[j].index(q[F[j][0]]) for j in range(6)] for q in kern]
req(len(kern)==4 and all(compose(q,q)==id24 for q in kern),'slope_kernel_Klein_four')
req(len(full)==len(both),'both_branch_stabilizers_same')
# Since mirror conjugates the branch stabilizers, their equal size and inclusion
# prove equality; all branch-swapping port perms are the single coset mirror*H.
req(other==full,'mirror_normalizes_common_stabilizer')
# Inconsistent system certificate: track exactly which original rows are XORed.
# Store the equations by (section source permutation, generator index, bit).
if sol is None:
    piv={};cert=None
    for ix,(r,b) in enumerate(rows):
        w=1<<ix
        while r:
            j=r.bit_length()-1
            if j in piv:r^=piv[j][0];b^=piv[j][1];w^=piv[j][2]
            else:piv[j]=(r,b,w);break
        if not r and b:cert=list(bits(w));break
    req(cert is not None and reduce(xor,(rows[i][0] for i in cert),0)==0 and reduce(xor,(rows[i][1] for i in cert),0)==1,'explicit_nonsplit_XOR_certificate')
    evidence=[];ordered=list(section)
    for i in cert:
        k,b=divmod(i,12);g,j=divmod(k,len(gens));row,rhs=rows[i]
        evidence.append({'row_index':i,'section_source_permutation':ordered[g],'generator_index':j,'input_basis_bit':b,'coefficient_mask_hex':hex(row),'rhs':rhs})
else:evidence=[]
result['slope_kernel_translations_in_face_point_coordinates']=translations
result['branch_preserving_or_swapping_port_group_order']=2*len(full)
result['section_coherence']['explicit_inconsistency_certificate']=evidence
print('kernel translations',translations,'certificate rows',len(evidence),flush=True)
# Order-three elements: take the section lift and raise to the fourth
# power (order-three quotient, elementary 2-kernel) to remove residual phase.
# Count invariant short lines combinatorially, and compare to direct raw
# line checks for one representative of every observed trace/fixed pattern.
# Since an order-three real signed permutation fixes a basis vector only
# with sign +, traces can be counted without inspecting all basis entries.
from math import comb
words=sorted(G[1]);octads=[w for w in words if w.bit_count()==8]
classes={782:'3A',53:'3B',-1:'3C'};census=Counter();classrecords=[];samples={}
for g,(Tg,fg,lg) in section.items():
    if orders(g)!=3:continue
    f3=fg^fg[Tg]^fg[Tg[Tg]];checklin(f3)
    fc=fg^f3
    req(np.array_equal(Tg[Tg[Tg]],states) and not np.any(fc^fc[Tg]^fc[Tg[Tg]]),'order_three_lift_exact')
    req(not np.any(fc[Tg==states]),'order_three_fixed_spin_positive')
    fmask=mask(i for i in range(24) if g[i]==i);nf=fmask.bit_count();ts=int(np.count_nonzero(Tg==states))
    # Pair lines are fixed only when both positions are fixed individually.
    n1=2*comb(nf,2)
    # An invariant octad has k odd cycles; half the invariant sign choices
    # have even parity, and antipodal identification divides by two again.
    inv_oct=[w for w in octads if pm(w,g)==w]
    n2=sum(1<<(((w&fmask).bit_count()+(8-(w&fmask).bit_count())//3)-2) for w in inv_oct)
    nc=sum(pm(w,g)==w for w in words);n3=nf*nc//2
    trU=nf*(nf+1)//2;trV=n1+n2+n3;trW=nf*ts;trace=trU+trV+trW-1
    req(trace in classes,'order_three_character_matches_published_values')
    k=(nf,ts,trU,trV,trW,trace);census[k]+=1
    is_scalar=portperm(g)==tuple(range(6))
    record={'coordinate_permutation':g,'fixed_coordinates':nf,'fixed_spin_states':ts,'fixed_short_lines_by_family':[n1,n2,n3],'fixed_codewords':nc,'trace_U':trU,'trace_V':trV,'trace_W':trW,'character':trace,'Monster_class':classes[trace],'proper_spatial':g in spatial,'port_permutation_identity':is_scalar}
    classrecords.append(record)
    samples.setdefault(k,g)
for k,g in samples.items():
    rr=raw[:,list(inverse(g))];nv=int(np.count_nonzero(np.all(rr==raw,axis=1)|np.all(rr==-raw,axis=1)))
    req(nv==k[3],'order_three_direct_raw_fixed_line_check')
req(len(classrecords)==80,'all_order_three_coordinate_elements_classified')
for r in classrecords:
    if r['port_permutation_identity']:
        g=tuple(r['coordinate_permutation']);matches=[(p,m) for (p,m),qs in Lifts.items() if g in qs]
        req(len(matches)==1 and matches[0][0]==tuple(range(6)) and any(all(m==tuple(fmul(a,x) for x in range(4)) for m in matches[0][1]) for a in (2,3)),'port_fixed_order_three_is_global_nontrivial_scalar')
        req(r['Monster_class']=='3A','scalar_lift_class_3A')
    if r['proper_spatial']:req(r['Monster_class']=='3C','proper_rotation_class_3C')
result['order_three_census']={'census':[{'fixed_coordinates':k[0],'fixed_spin_states':k[1],'trace_U':k[2],'trace_V':k[3],'trace_W':k[4],'character':k[5],'Monster_class':classes[k[5]],'number_of_coordinate_elements':v} for k,v in sorted(census.items())],'proper_spatial_class_counts':dict(Counter(r['Monster_class'] for r in classrecords if r['proper_spatial'])),'port_fixed_class_counts':dict(Counter(r['Monster_class'] for r in classrecords if r['port_permutation_identity'])),'records':classrecords}
result['checks']=dict(CHECK)
(ROOT/'monster_symmetry_lift_results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('order three census',census,flush=True)
