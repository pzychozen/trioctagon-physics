"""CP10: full classical triality in the CP09 hyperbolic gauge, mixed classes,
subgroup growth. Exact integer arithmetic; numpy and sympy required.
Source: Seysen arXiv:2002.10921v5, sections 5–10.
"""
from itertools import combinations, permutations, product
from collections import Counter
from functools import reduce
from operator import xor
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup
ROOT=Path(__file__).resolve().parent
prior=json.loads((ROOT/'monster_symmetry_lift_results.json').read_text())
Ghash=json.loads((ROOT/'monster_gluing_results.json').read_text())['retained_golay_hashes']['1']
N=24; M=4096; MASK=M-1; ALL=(1<<24)-1
checks=Counter()
def req(v,name,n=1):
    if not v: raise AssertionError(name)
    checks[name]+=n
def bits(x):
    while x:
        b=x&-x; yield b.bit_length()-1; x^=b
def mask(xs): return sum(1<<i for i in xs)
def par(x): return int(x).bit_count()&1
def span(gs):
    s={0}
    for g in gs:s|={w^g for w in s}
    return s
def ind(gs):
    b={};out=[]
    for g in gs:
        x=int(g)
        while x:
            j=x.bit_length()-1
            if j in b:x^=b[j]
            else:b[j]=x;out.append(int(g));break
    return out
def apply(cols,w):return reduce(xor,(cols[i] for i in bits(int(w))),0)
def pm(w,p):return mask(p[i] for i in bits(int(w)))
def compose(p,q):return tuple(p[i] for i in q)
def sign(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))
C=span(mask(v for v in range(8) if (v^u).bit_count()<=1) for u in range(8))
D=span(mask([u,u^(1<<p[0]),u^(1<<p[0])^(1<<p[1]),u^7]) for u,p in product(range(8),permutations(range(3))) if sign(p)*(-1)**par(u)==1)
G={(a^c)|((b^c)<<8)|((a^b^c)<<16) for a,b,c in product(C,C,D)}
req(len(G)==M and sha256(b''.join(w.to_bytes(3,'little') for w in sorted(G))).hexdigest()==Ghash,'retained_Golay')
GB=ind([ALL]+sorted(G)); W=[apply(GB,i) for i in range(M)]; wc={w:i for i,w in enumerate(W)}
octads=sorted(w for w in G if w.bit_count()==8)
qv=np.array([w.bit_count()//4&1 for w in W],dtype=np.uint8)
coef=qv.copy(); S=np.arange(M,dtype=np.int64); pc=np.array([par(i) for i in S],dtype=np.uint8)
for i in range(12):
    sel=S[(S>>i)&1!=0];coef[sel]^=coef[sel^(1<<i)]
terms=list(map(int,np.flatnonzero(coef)));req(all(1<=t.bit_count()<=3 and not t&1 for t in terms),'cubic_no_Omega')
F=np.zeros(M,dtype=np.int64)
for t in terms:
    ix=list(bits(t))
    for j in ix if len(ix)!=2 else ix[1:]:
        left=(t^(1<<j)) or t; F[(S&left)==left]^=1<<j
def theta(a,b):return par(int(F[a])&int(b))
req(np.array_equal(pc[F&S],qv),'Parker_square_all',M)
B=sp.Matrix(prior['new_Leech_basis']); J=B.T*B/8; Back=prior['hyperbolic_basis']
Bin=B.inv(); den=int(sp.ilcm(*[x.q for x in Bin])); Bin=np.asarray(Bin*den,dtype=np.int64); BN=np.asarray(B,dtype=np.int64)
Jr=[mask(j for j in range(N) if int(J[i,j])&1) for i in range(N)]
def polar(a,b):return par(apply(Jr,a)&b)
Fwd=[mask(i for i,z in enumerate(Back[12:]+Back[:12]) if polar(1<<j,z)) for j in range(N)]
req(all(apply(Fwd,v)==1<<i for i,v in enumerate(Back)),'retained_hyperbolic_basis')
fw=np.array(Fwd,dtype=np.int64)
def hyp_batch(raw):
    c=np.asarray(raw,dtype=np.int64)@Bin.T
    req(not np.any(c%den),'integer_coordinates')
    return np.bitwise_xor.reduce(((c//den)&1)*fw,axis=-1)
def hyp(raw):return int(hyp_batch(raw))
def vp(w):return np.array([(w>>i)&1 for i in range(N)],dtype=np.int64)
I=np.eye(N,dtype=np.int64);ones=np.ones(N,dtype=np.int64)
def mul(a,b):
    r,s=a;u,v=b;return r^u,s^v^par((r>>12)&(u&MASK))
def prod(xs):return reduce(mul,xs,(0,0))
def ps(r):return r,0
Xi=[ps(hyp(ones-4*I[i])) for i in range(N)]
Xom=ps(hyp(8*I[0]));sh=Xi[0][0]&MASK
req(sh!=0 and all((r&MASK)==sh and not par((r>>12)&sh) for r,s in Xi),'source_odd_cocode_shifts')
req(all(mul(x,y)==mul(y,x) for x,y in product(Xi,repeat=2)),'cocode_commuting')
req(all(prod(Xi[i] for i in bits(w))==(0,0) for w in GB),'cocode_relations_on_Golay_basis')
def xdelt(w):return prod(Xi[i] for i in bits(int(w)))
req(all(xdelt((1<<i)^(1<<j))==ps(hyp(4*(I[i]-I[j]))) and mul(Xom,xdelt((1<<i)^(1<<j)))==ps(hyp(4*(I[i]+I[j]))) for i,j in combinations(range(N),2)),'source_pair_dictionary',552)
H=[hyp(2*vp(w if w.bit_count()%8==0 else ALL^w)) for w in W]
req(H[1]==Xom[0],'Omega_class')
Xd=[(0,0)]*M
for m in range(1,M):
    b=m&-m;a=m^b
    v=mul(mul(Xd[a],ps(H[b])),xdelt(W[a]&W[b]))
    Xd[m]=(v[0],v[1]^theta(a,b)); req(v[0]==H[m],'x_d_class_recursive')
req(Xd[1]==Xom,'Omega_sign')
HR=np.array(H,dtype=np.int64);HS=np.array([s for _,s in Xd],dtype=np.uint8);XIR=np.array([r for r,s in Xi],dtype=np.int64);WW=np.array(W,dtype=np.int64)
for a in range(M):
    dz=WW[a]&WW;cr=np.zeros(M,dtype=np.int64)
    for i in bits(W[a]):cr^=((dz>>i)&1)*XIR[i]
    left=HR[a]^HR;right=HR[a^S]^cr
    ls=HS[a]^HS^pc[(HR[a]>>12)&(HR&MASK)]
    rs=HS[a^S]^pc[int(F[a])&S]^pc[(HR[a^S]>>12)&(cr&MASK)]
    req(np.array_equal(left,right) and np.array_equal(ls,rs),'source_xd_xe_all',M)
print('full source xd relations',flush=True)
raw=[]
for i,j in combinations(range(N),2):
    for s in (-1,1):raw.append(4*(I[i]+s*I[j]))
for w in octads:
    ix=list(bits(w))
    for b in range(256):
        if par(b):continue
        r=np.zeros(N,dtype=np.int64)
        for k,i in enumerate(ix):r[i]=2*(1-2*(b>>k&1))
        if r[ix[0]]>0:raw.append(r)
for w in sorted(G):
    r=ones-2*vp(w)
    for i in range(N):
        v=r.copy();v[i]*=-3
        if v[0]>0:raw.append(v)
raw=np.array(raw,dtype=np.int64); RR=hyp_batch(raw); lkup={int(r):i for i,r in enumerate(RR)}
req(len(lkup)==98280 and np.all(np.sum(raw*raw,axis=1)==32),'short_lines_rebuilt')
# Source 4096_x is written as a right module. In this Pauli column
# representation the source orbit basis d^± uses P(x_d) on 1^±,
# not P(x_d^{-1}); the latter inserts q(d) and fails VWW covariance.
def spin(d,minus):
    r,s=Xd[d];t=sh if minus else 0
    return (t^(r&MASK), s^par((r>>12)&t))
reps=list(range(0,M,2));plus=[spin(d,False) for d in reps];minus=[spin(d,True) for d in reps]
req(len({t for t,s in plus+minus})==M,'spin_dictionary_bijective')
for d in range(M):
    for m in (False,True):
        t,s=spin(d,m);u,v=spin(d^1,m);req(t==u and (s^v)==int(m),'spin_Omega_identifications')
U=list(combinations(range(N),2));Ui={(i,i):i for i in range(N)};Ui.update({pair:N+j for j,pair in enumerate(U)})
V0=300;W0=98580;DIM=196884
vid=lambda r:V0+lkup[r]
wid=lambda t,i:W0+N*t+i
# Columns scaled by 8. Standard formula (8.1.1–4).
mono={};blocks=[]
for i in range(N):mono[i]=[(i,8)]
for i,k in U:
    a=Ui[i,k];v=vid(xdelt((1<<i)^(1<<k))[0]);w=vid(mul(Xom,xdelt((1<<i)^(1<<k)))[0])
    mono[a]=[(v,8),(w,-8)];mono[v]=[(v,4),(w,4),(a,4)];mono[w]=[(a,4),(v,-4),(w,-4)]
for d in reps:
    word=W[d];r,s=Xd[d]
    for i in range(N):
        m=(word>>i)&1
        a=mul(mul(Xom if m^int(qv[d]) else (0,0),(r,s)),Xi[i]);x=vid(a[0]);xs=a[1]
        t,ys=spin(d,True);y=wid(t,i);ys^=m
        t,zs=spin(d,False);z=wid(t,i);zs^=int(qv[d])
        req(x not in mono and y not in mono and z not in mono,'odd_triple_disjoint')
        mono[x]=[(y,8*(1-2*(xs^ys)))];mono[y]=[(z,8*(1-2*(ys^zs)))];mono[z]=[(x,8*(1-2*(zs^xs)))];
for w in octads:
    d=wc[w];ix=list(bits(w));ds=[mask(ix[i] for i in bits(b)) for b in range(256) if not par(b) and not b&128]
    signs=[];ids=[]
    for v in ds:
        a=mul(mul(Xom if v.bit_count()//2&1 else (0,0),Xd[d]),xdelt(v));ids.append(vid(a[0]));signs.append(1-2*a[1])
    req(len(set(ids))==64 and not set(ids)&mono.keys(),'octad_dictionary_unique')
    Fh=np.array([[(-1)**par(a&b) for b in ds] for a in ds],dtype=np.int64)
    M8=np.array(signs,dtype=np.int64)[:,None]*np.array([(-1)**(v.bit_count()//2) for v in ds],dtype=np.int64)[:,None]*Fh*np.array(signs,dtype=np.int64)[None,:]
    req(np.array_equal(M8@M8@M8,512*np.eye(64,dtype=np.int64)) and np.array_equal(M8.T@M8,64*np.eye(64,dtype=np.int64)),'octad_triality_order_orthogonality')
    blocks.append((w,tuple(ids),M8,ds))
req(len(mono)+sum(len(b[1]) for b in blocks)==DIM and len(set(mono)|{i for _,ids,_,_ in blocks for i in ids})==DIM,'full_triality_dictionary_coverage')
metric=np.ones(DIM,dtype=np.int64);metric[24:300]=2
for i,col in mono.items():
    acc={i:1}
    for _ in range(3):
        out=Counter()
        for j,v in acc.items():
            for k,c in mono[j]:out[k]+=v*c
        acc={k:v for k,v in out.items() if v}
    req(acc=={i:512},'monomial_small_block_order3')
    req(sum(c*c*int(metric[k]) for k,c in col)==64*metric[i],'small_block_norm')
for i,j in U:
    a=Ui[i,j];v=vid(xdelt((1<<i)^(1<<j))[0]);w=vid(mul(Xom,xdelt((1<<i)^(1<<j)))[0]);ix=[a,v,w]
    mat=np.array([[dict(mono[c]).get(r,0) for c in ix] for r in ix],dtype=np.int64)
    req(np.array_equal(mat.T@np.diag(metric[ix])@mat,64*np.diag(metric[ix])),'pair_block_metric')
trace8=sum(dict(c).get(i,0) for i,c in mono.items())+sum(int(np.trace(b[2])) for b in blocks)
req(trace8==8*783,'classical_tau_character')
print('full tau constructed',len(mono),'octad blocks',len(blocks),'trace',trace8//8-1,flush=True)
gens=[tuple(p) for p in prior['lift_group_generators']];id24=tuple(range(N));genT=[];genf=[]
for r in prior['extraspecial_lifts']:
    a=r['spin_permutation_columns'];t=np.array([apply(a,i) for i in range(M)],dtype=np.int64);f=np.zeros(M,dtype=np.uint8)
    for i,j in r['spin_quadratic_pairs']:f^=((S>>i)&(S>>j)&1).astype(np.uint8)
    req(t[sh]==sh and f[sh]==0,'fix_both_spin_origin_lines');req((Xom[0]&MASK)==0 and np.array_equal(pc[(Xom[0]>>12)&t],pc[(Xom[0]>>12)&S]),'retained_lift_fixes_xOmega',M);genT.append(t);genf.append(f)
sec={id24:(S.copy(),np.zeros(M,dtype=np.uint8))};queue=[id24]
for g in queue:
    t,f=sec[g]
    for j,p in enumerate(gens):
        h=compose(p,g)
        if h not in sec:sec[h]=(genT[j][t],f^genf[j][t]);queue.append(h)
req(len(sec)==576,'retained_coordinate_group')
units=1<<np.arange(12,dtype=np.int64);ker=[]
for g,(t,f) in sec.items():
    for j,p in enumerate(gens):
        tt,ff=sec[compose(p,g)];d=f^genf[j][t]^ff;out=d[np.argsort(tt)];b=mask(i for i,k in enumerate(units) if out[k]);
        req(np.array_equal(genT[j][t],tt) and np.array_equal(out,pc[b&S]),'section_defects',M);ker.append(b)
kb=ind(ker);req(len(kb)==11 and all(not par(b&sh) for b in kb),'even_cocode_kernel')
def full_action(g,t,f):
    g=np.array(g,dtype=np.int64);q=np.empty(DIM,dtype=np.int64);s=np.ones(DIM,dtype=np.int64)
    for (i,j),k in Ui.items():q[k]=Ui[tuple(sorted((int(g[i]),int(g[j]))))]
    rr=hyp_batch(raw[:,np.argsort(g)]);q[V0:W0]=[vid(int(r)) for r in rr];s[V0:W0]=1-2*f[RR&MASK].astype(np.int64)
    q[W0:]=(W0+N*t[:,None]+g[None,:]).ravel();s[W0:]=np.repeat(1-2*f.astype(np.int64),N)
    req(len(set(q))==DIM,'full_action_permutation');return q,s
blockof={int(i):(j,k) for j,(_,ids,_,_) in enumerate(blocks) for k,i in enumerate(ids)}
for g,t,f in zip(gens,genT,genf):
    p,s=full_action(g,t,f)
    for i,col in mono.items():
        req({int(p[j]):int(c*s[j]) for j,c in col}=={j:int(c*s[i]) for j,c in mono[int(p[i])]},'commute_tau_sparse_columns')
    for _,ids,mat,_ in blocks:
        ix=np.array(ids,dtype=np.int64);dest=[blockof[int(p[j])] for j in ix];bid=dest[0][0];req(all(j==bid for j,k in dest),'octad_block_permutation')
        order=[k for j,k in dest];mat2=blocks[bid][2][np.ix_(order,order)]
        req(np.array_equal(s[ix,None]*mat,mat2*s[ix][None,:]),'commute_tau_octad_coefficients',64**2)
print('commutation verified for six full lifts',flush=True)
by_class=Counter(); records=[]; lift_count=Counter();samples={}
for g,(t,f) in sec.items():
    if g==id24 or compose(compose(g,g),g)!=id24:continue
    f3=f^f[t]^f[t[t]];ff=f^f3;req(np.array_equal(t[t[t]],S) and not np.any(ff^ff[t]^ff[t[t]]),'corrected_order3')
    n=sum(i==j for i,j in enumerate(g));fixed_spin=int(np.count_nonzero(t==S));kfix=fixed_spin.bit_length()-1
    req(2**kfix==fixed_spin and not np.any(ff[t==S]),'fixed_spin_trace')
    count=0
    for b in span(kb):
        row=lambda z:mask(i for i,u in enumerate(units) if par(b&int(z[u])))
        if (b^row(t)^row(t[t]))==0:count+=1
    req(count==2**(12-kfix),'order_three_lift_fibre')
    hist=Counter();num=0
    for w,ids,mat,ds in blocks:
        if pm(w,g)!=w:continue
        val=sum((-1)**(v.bit_count()//2+par(v&pm(v,g))) for v in ds)
        req(val%8==0,'mixed_octad_integral_trace');num+=val;hist[(sum(g[i]==i for i in bits(w)),val//8)]+=1
    mixed=n+num//8-1
    base=next(r['character'] for r in prior['order_three_census']['records'] if tuple(r['coordinate_permutation'])==g)
    req((base,mixed) in {(782,53),(-1,-1)},'mixed_character_value')
    by_class[(base,mixed)]+=1;lift_count[base]+=count
    records.append({'permutation':g,'coordinate_fixed':n,'spin_fixed':fixed_spin,'base_character':base,'mixed_character':mixed,'order_three_lifts':count,'fixed_octad_trace_histogram':[{'fixed_points':k[0],'trace':k[1],'count':v} for k,v in sorted(hist.items())]});samples.setdefault(base,(g,t,ff,mixed))
for base,(g,t,f,mixed) in samples.items():
    p,s=full_action(g,t,f);tr=0
    for i in range(DIM):
        j=int(p[i])
        if j in mono:val=dict(mono[j]).get(i,0)
        elif i in blockof and blockof[i][0]==blockof[j][0]:val=blocks[blockof[j][0]][2][blockof[i][1],blockof[j][1]]
        else:val=0
        tr+=int(s[i])*int(val)
    req(tr==8*(mixed+1),'mixed_character_direct_full_dictionary',DIM)
req(by_class=={(782,53):8,(-1,-1):72},'all_mixed_classes')
Q=PermutationGroup([Permutation(list(g)) for g in gens]);req(Q.order()==576,'permutation_group_order')
trials=[];found=None
for o in octads:
    comp=ALL^o;A=sorted(w for w in G if not w&o);b=ind([comp]+A);req(len(b)==5,'octad_complement_affine_rank')
    labels={sum(((w>>i)&1)<<j for j,w in enumerate(b[1:])):i for i in bits(comp)};req(len(labels)==16,'octad_complement_all_affine_points')
    for step in (1,2,4,8):
        p=list(range(N))
        for u,i in labels.items():p[i]=labels[u^step]
        req({pm(w,p) for w in G}==G,'new_translation_full_code',M)
        group=PermutationGroup([Permutation(list(g)) for g in gens]+[Permutation(p)])
        order=int(group.order());trials.append({'octad':o,'step':step,'permutation':p,'order':order})
        if order==244823040:
            found={'octad':o,'affine_basis':b,'complement_coordinates':labels,'step':step,'permutation':p,'order':order,'base':group.base,'stabilizer_orbit_sizes':[len(x) for x in group.basic_orbits]};break
    if found:break
req(found is not None,'one_extra_permutation_generates_M24')
from math import prod as mprod
req(mprod(found['stabilizer_orbit_sizes'])==244823040,'M24_stabilizer_chain')
Horder=576*2**11; Rorder=3*Horder; pre=2**35*6*576;n0=2**35*6*244823040
permutation_trials=trials
# Verify actual product covariance of the full dictionary on a targeted set
# of nonzero and zero trilinear triples, including octad Hadamard blocks.
# Scaled by 32; coefficients from CP05, derived directly from Qx and raw lattice.
from functools import lru_cache
Ukeys=[None]*300
for ij,k in Ui.items():Ukeys[k]=ij

def sector(i):return 0 if i<V0 else 1 if i<W0 else 2
def u_entries(i):
    a,b=Ukeys[i];return ((a,b),) if a==b else ((a,b),(b,a))
def w_coords(i):return divmod(i-W0,N)
@lru_cache(maxsize=1000000)
def tri32(a,b,c):
    a,b,c=sorted((a,b,c));sa,sb,sc=map(sector,(a,b,c))
    if (sa,sb,sc)==(0,0,0):
        return 128*sum(j==k and l==m and n==i for i,j in u_entries(a) for k,l in u_entries(b) for m,n in u_entries(c))
    if (sa,sb,sc)==(0,1,1):
        if b!=c:return 0
        i,j=Ukeys[a];v=raw[b-V0];return 4*int(v[i]*v[j])*(1 if i==j else 2)
    if (sa,sb,sc)==(0,2,2):
        s,i=w_coords(b);t,j=w_coords(c)
        if s!=t:return 0
        return 32*int((i,j) in u_entries(a))+4*int(i==j and Ukeys[a][0]==Ukeys[a][1])
    if (sa,sb,sc)==(1,1,1):
        r,s,t=map(lambda i:int(RR[i-V0]),(a,b,c))
        return 32*(1-2*par((r>>12)&(s&MASK))) if r^s^t==0 else 0
    if (sa,sb,sc)==(1,2,2):
        r=int(RR[a-V0]);s,i=w_coords(b);t,j=w_coords(c)
        if s^t!=(r&MASK):return 0
        v=raw[a-V0];return (1-2*par((r>>12)&s))*(4*int(i==j)-int(v[i]*v[j]))
    return 0

def tau_col(i):
    if i in mono:return mono[i]
    j,k=blockof[i];_,ids,mat,_=blocks[j];return [(v,int(mat[l,k])) for l,v in enumerate(ids)]
def trtest(a,b,c):
    v=tri32(a,b,c);t=0
    for i,x in tau_col(a):
        for j,y in tau_col(b):
            for k,z in tau_col(c):t+=x*y*z*tri32(i,j,k)
    if t!=512*v:print('FAIL',a,b,c,'type',[sector(i) for i in (a,b,c)],'val',v,'transformed',t,'columns',tau_col(a)[:4],tau_col(b)[:4],tau_col(c)[:4],flush=True)
    req(t==512*v,'full_tau_targeted_trilinear_covariance');return v
rng=np.random.default_rng(1012026)
# Explicit nonzero UUU, UVV, UWW, VWW and VVV, with each short family.
trials=Counter();nonzero=Counter()
def probe(a,b,c):
    typ=''.join('UVW'[sector(i)] for i in sorted((a,b,c)))
    trials[typ]+=1;nonzero[typ]+=int(trtest(a,b,c)!=0)
for _ in range(24):
    i,j,k=map(int,rng.choice(N,3,replace=False));a,b,c=[Ui[tuple(sorted(x))] for x in ((i,j),(j,k),(i,k))];probe(a,b,c)
    s=int(rng.integers(M));probe(i,wid(s,i),wid(s,i))
for lo,hi in ((0,552),(552,49128),(49128,98280)):
    for ridx in rng.choice(np.arange(lo,hi),12,replace=False):
        r=int(RR[ridx]);v=raw[ridx];i=int(np.flatnonzero(v)[0]);probe(i,V0+int(ridx),V0+int(ridx))
        s=int(rng.integers(M));probe(V0+int(ridx),wid(s,i),wid(s^(r&MASK),i))
        # Select a short neighbour, preferably outside the dense 64^3 case.
        # In every family there are nonzero pair-vector neighbours.
        candidates=[j for j in range(552) if int(RR[j])^r in lkup]
        req(bool(candidates),'targeted_short_neighbour_exists')
        j=int(rng.choice(candidates));probe(V0+int(ridx),V0+j,vid(r^int(RR[j])))
# An all-octad triple deliberately tests the 64^3 dense Fourier interaction.
for _ in range(3):
    a=int(rng.integers(552,49128));r=int(RR[a]);ss=[j for j in range(552,49128) if (r^int(RR[j])) in lkup and 552<=lkup[r^int(RR[j])]<49128]
    b=int(rng.choice(ss));probe(V0+a,V0+b,vid(r^int(RR[b])))
for _ in range(24):probe(*map(int,rng.integers(DIM,size=3)))
# Preserve a falsification of the inverse-action sign convention.  Replacing
# d^± by (-1)^q(d)d^± conjugates the correct triality by a diagonal S
# on W alone, leaving the independently defined multiplication unchanged.
bad_sign=np.ones(DIM,dtype=np.int64)
for d in reps:
    for minus_flag in (False,True):
        t,_=spin(d,minus_flag)
        bad_sign[wid(t,0):wid(t,0)+N]=1-2*int(qv[d])
witness=(87891,119364,192060)
def transformed_tri(witness,signs):
    a,b,c=witness;total=0
    for i,x in tau_col(a):
        for j,y in tau_col(b):
            for k,z in tau_col(c):
                total+=int(signs[a]*signs[i]*signs[b]*signs[j]*signs[c]*signs[k])*x*y*z*tri32(i,j,k)
    return total
old_value=tri32(*witness);good_value=transformed_tri(witness,np.ones(DIM,dtype=np.int64));bad_value=transformed_tri(witness,bad_sign)
req((old_value,good_value,bad_value)==(3,1536,-1536),'inverse_action_sign_negative_control')
negative={'witness_basis_indices':witness,'tri32_original':old_value,'correct_tau_512_times_tri32':good_value,'incorrect_tau_512_times_tri32':bad_value}
tri32.cache_clear()
print('trilinear covariance',trials,'nonzero',nonzero,flush=True)
# One additional generator of Co_1, made directly from a genuine Golay sextet.
# This is not our six-port partition. Every pair of tetrads in the sextet
# has octad union. Source Seysen (9.5.4), using column-vector convention.
tetrad=mask(range(4));partners=[w^tetrad for w in octads if w&tetrad==tetrad]
sextet=[tetrad]+sorted(partners)
req(len(sextet)==6 and sum(sextet)==ALL and all((a|b) in G and not a&b for a,b in combinations(sextet,2)),'sextet_partition')
top=next(mask(q) for q in product(*[list(bits(t)) for t in sextet]) if all((mask(q)^t) in G for t in sextet))
O2=np.zeros((N,N),dtype=np.int64)
for t in sextet:
    ix=list(bits(t));a=2*np.eye(4,dtype=np.int64)-np.ones((4,4),dtype=np.int64);row=next(j for j,i in enumerate(ix) if top>>i&1);a[row]*=-1;O2[np.ix_(ix,ix)]=a
req(np.array_equal(O2.T@O2,4*I) and np.array_equal(O2@O2@O2,8*I),'nonmonomial_O_order3_orthogonal')
req(not np.any((O2@BN)%2),'nonmonomial_lattice_integral_raw')
BC=(O2@BN)//2;change=sp.Matrix(BN.tolist()).inv()*sp.Matrix(BC.tolist());req(all(v.q==1 for v in change) and change.det()==1,'nonmonomial_exact_lattice_automorphism')
base_raw=(BN@np.array([[(w>>j)&1 for w in Back] for j in range(N)],dtype=np.int64)).T
req(not np.any(base_raw@O2.T%2),'quotient_images_integral')
SC=list(map(int,hyp_batch(base_raw@O2.T//2)))
def hp(a,b):return par(((a>>12)&(b&MASK))^((b>>12)&(a&MASK)))
req(len(ind(SC))==24 and all(not par((r>>12)&(r&MASK)) for r in SC),'xi_quotient_rank_quadratic')
req(all(hp(a,b)==int(i//12!=j//12 and i%12==j%12) for i,a in enumerate(SC) for j,b in enumerate(SC)),'xi_quotient_polar_basis',576)
# Build an actual real Clifford lift, not just a quotient matrix. Set signs
# of the 24 generator images positive, use a common + eigenvector of Z'_j,
# and create all columns by the transformed X generators. Different signs
# choose another element in the same Qx coset. The normalization is exact.
def pauli_vec(v,r):return v[S^(r&MASK)]*(1-2*pc[(r>>12)&(S^(r&MASK))].astype(np.int64))
base=None
for j in range(M):
    w=np.zeros(M,dtype=np.int64);w[j]=1
    for r in SC[12:]:
        w=w+pauli_vec(w,r)
        if not np.any(w):break
        g0=int(np.gcd.reduce(w));w//=abs(g0)
    if np.any(w):base=w;break
req(base is not None and all(np.array_equal(pauli_vec(base,r),base) for r in SC[12:]),'xi_spin_origin_eigenvector')
from math import isqrt
norm2=int(base@base);norm=isqrt(norm2);req(norm*norm==norm2 and set(map(int,np.unique(base)))<={-1,0,1},'xi_exact_rational_spin_normalization')
mat=np.empty((M,M),dtype=np.int8);mat[:,0]=base
for j in range(1,M):
    b=j&-j;r=SC[b.bit_length()-1];mat[:,j]=pauli_vec(mat[:,j^b].astype(np.int64),r)
req(np.all(np.count_nonzero(mat,axis=0)==norm2),'xi_spin_column_norms',M)
# Test every column for the 24 generator intertwining equations. Distinct
# joint eigenvalues of the transformed Z generators imply orthogonality.
for j,r in enumerate(SC):
    dest=S^(r&MASK);phase=1-2*pc[(r>>12)&dest].astype(np.int8)
    lhs=mat[dest,:]*phase[:,None]
    rhs=mat[:,S^(1<<j)] if j<12 else mat*(1-2*((S>>(j-12))&1).astype(np.int8))[None,:]
    req(np.array_equal(lhs,rhs),'xi_spin_intertwiner_columns',M)
# Map every short line, and verify its quotient and sign using the full
# extraspecial group multiplication. There is no need for dense Griess matrix.
newraw=raw@O2.T;req(not np.any(newraw%2),'xi_all_short_images_integral');newraw//=2
rnew=hyp_batch(newraw);ix=np.array([lkup[int(r)] for r in rnew],dtype=np.int64)
req(np.all(np.all(newraw==raw[ix],axis=1)|np.all(newraw==-raw[ix],axis=1)),'xi_all_short_lines',98280)
# P(a,b) ordered product X generators then Z generators; central sign of
# transformed product from bilinear Pauli multiplication.
rl=np.zeros(len(RR),dtype=np.int64);sg=np.zeros(len(RR),dtype=np.uint8)
for j,r in enumerate(SC):
    sel=(RR>>j)&1;sg^=(sel*pc[(rl>>12)&(r&MASK)]).astype(np.uint8);rl^=sel*r
req(np.array_equal(rl,rnew),'xi_all_short_quotient_images',98280)
# xOmega is the second nontrivial involution of the standard four-group,
# up to naming x,y,z. Its image moves outside that four-group.
r0=apply(SC,Xom[0]);req(r0 not in (0,Xom[0]),'xi_moves_standard_four_group')
# Additional M24 generator's explicit lift in same gauge, via quadratic phase.
# It preserves the two spin-origin vectors because sh is a single basis bit.
g=tuple(found['permutation']);cols=list(map(int,hyp_batch(base_raw[:,np.argsort(g)])))
req(all(not r&MASK for r in cols[12:]),'extra_coordinate_preserves_pair_Lagrangian')
pa=[r&MASK for r in cols[:12]];pb=[r>>12 for r in cols[:12]];pairs=[(i,j) for i,j in combinations(range(12),2) if par(pb[i]&pa[j])]
t=np.array([apply(pa,i) for i in range(M)],dtype=np.int64);f=np.zeros(M,dtype=np.uint8)
for i,j in pairs:f^=((S>>i)&(S>>j)&1).astype(np.uint8)
req(t[sh]==sh and f[sh]==0,'extra_coordinate_even_standard_lift')
req(np.array_equal(pc[(Xom[0]>>12)&t],pc[(Xom[0]>>12)&S]),'extra_lift_fixes_xOmega',M)
req(len(ind(cols))==24 and all(not par((r>>12)&(r&MASK)) for r in cols),'extra_lift_quotient_rank_quadratic')
req(all(hp(a,b)==int(i//12!=j//12 and i%12==j%12) for i,a in enumerate(cols) for j,b in enumerate(cols)),'extra_lift_quotient_polar_basis',576)
for j,r in enumerate(cols):
    a=(1<<j)&MASK;b=(1<<j)>>12
    req(np.array_equal(t[S^a],t^(r&MASK)) and np.array_equal(f[S^a]^pc[b&S],f^pc[(r>>12)&t]),'extra_coordinate_spin_intertwiner',M)
p,s=full_action(g,t,f)
for i,col in mono.items():req({int(p[j]):int(c*s[j]) for j,c in col}=={j:int(c*s[i]) for j,c in mono[int(p[i])]},'extra_lift_commutes_tau_sparse')
for _,ids,a,_ in blocks:
    ix=np.array(ids,dtype=np.int64);dest=[blockof[int(p[j])] for j in ix];bid=dest[0][0];req(all(j==bid for j,k in dest),'extra_lift_octad_block');order=[k for j,k in dest];b=blocks[bid][2][np.ix_(order,order)];req(np.array_equal(s[ix,None]*a,b*s[ix][None,:]),'extra_lift_commutes_tau_octads',4096)
# Store explicit generator data, sufficient to regenerate the full action.
extra={'inverse_action_sign_negative_control':negative,'targeted_trilinear_probes':dict(trials),'targeted_nonzero_probes':dict(nonzero),'extra_coordinate_lift':{'quotient_columns':cols,'spin_permutation_columns':pa,'spin_quadratic_pairs':pairs},'nonmonomial_generator':{'sextet':sextet,'top_row':top,'O2':O2.tolist(),'quotient_columns':SC,'spin_origin_support_first':int(np.flatnonzero(base)[0]),'spin_origin_vector':base.tolist(),'spin_denominator':norm,'spin_nonzero_per_column':norm2,'xOmega_quotient_image':r0,'short_line_sign_sha256':sha256(sg.tobytes()).hexdigest()},'full_Monster_generation':'Conditional on classical Griess identification and maximality: 6 retained lifts + 24 Pauli generators + tau + extra coordinate lift + nonmonomial Clifford lift = 33 explicit generators. No enumeration of Monster.'}
print('xi',sextet,'top',top,'spin support',norm2,'xOmega image',r0,flush=True)

# Joint eigenvalue multiplicities on the 196883-dimensional complexification
# for the commuting order-three pair. The character sum over each nontrivial
# cyclic factor is 2 for the trivial character, -1 otherwise.
joint=[]
for i,j in product(range(3),repeat=2):
    a=2 if i==0 else -1;b=2 if j==0 else -1
    n=196883+782*(a+b)+53*a*b
    req(n%9==0 and n>=0,'joint_character_multiplicity_integral');joint.append({'g_exponent':i,'tau_exponent':j,'multiplicity':n//9})
req(sum(r['multiplicity'] for r in joint)==196883,'joint_character_dimension')
results={'scope':'Full classical tau dictionary in retained CP09 gauge; exact group and mixed trace checks; conjugator in Monster not constructed.',
'input_Golay_sha256':Ghash,'code_basis':GB,'Parker_factor_row_masks':F.tolist(),'source_xd_signed_labels':Xd,'source_xi_signed_labels':Xi,'source_xOmega':Xom,'spin_origin_minus_index':sh,'spin_dictionary_plus':plus,'spin_dictionary_minus':minus,
'full_tau':{'dimension':DIM,'sparse_small_columns':len(mono),'octad_blocks':len(blocks),'scale':8,'trace':trace8//8,'irreducible_character':trace8//8-1,'construction':'matrix dictionary rebuilt by script; all integer blocks, not stored densely'},
'group':{'H_order':Horder,'even_cocode_kernel_basis':kb,'H_with_tau_order':Rorder,'H_with_tau_structure':'direct product H x C3','Qx_H_tau_order':pre,'N0_order':n0,'conjugacy_inside_N0':False,'conjugacy_inside_Gx0':False,'conjugacy_inside_full_Monster':'exists by class, explicit element not found'},
'mixed_census':records,'commuting_3A_pair_joint_eigenvalues':joint,'order_three_lift_counts':{str(k):v for k,v in lift_count.items()},'direct_product_order_three_class_counts':{'3A':lift_count[782]+2,'3B':2*lift_count[782],'3C':3*lift_count[-1]},
'M24_extension':{'trials':permutation_trials,'selected':found},'additional':extra,'checks':dict(checks)}
(ROOT/'monster_triality_results.json').write_text(json.dumps(results,indent=2,sort_keys=True)+'\n')
print('mixed',by_class,'lift counts',lift_count,'M24 extension',found,'checks',checks,flush=True)
