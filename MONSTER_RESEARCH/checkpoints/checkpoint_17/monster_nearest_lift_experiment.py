"""CP14: exact lifts of CP12 nearest sextets and their geometric subgroup.
Standalone from preserved JSON inputs; NumPy, SciPy, SymPy. No repo writes.
All matrices are integer numerators of dyadic/rational matrices. No mmgroup.
"""
from pathlib import Path
from itertools import combinations, permutations, product
from functools import reduce
from operator import xor
from collections import Counter
from hashlib import sha256
from math import isqrt
import json
import numpy as np
import sympy as sp
from scipy.sparse import csr_matrix, eye as speye
from sympy.combinatorics import Permutation, PermutationGroup
ROOT=Path(__file__).resolve().parent
FILES=['monster_symmetry_lift_results.json','monster_triality_results.json','monster_reconnection_results.json']
cp9,cp10,cp12=[json.loads((ROOT/f).read_text()) for f in FILES]
N=24; M=4096; MASK=M-1; ALL=(1<<24)-1
checks=Counter()
def req(ok,k,n=1):
    if not ok:raise AssertionError(k)
    checks[k]+=n
def bits(x):
    x=int(x)
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b
def mask(xs):return sum(1<<int(i) for i in xs)
def par(x):return int(x).bit_count()&1
def span(gs):
    s={0}
    for g in gs:s|={x^g for x in s}
    return s
def ind(gs):
    basis={};out=[]
    for g in gs:
        v=int(g)
        while v:
            j=v.bit_length()-1
            if j in basis:v^=basis[j]
            else:basis[j]=v;out.append(int(g));break
    return out
def apply(cols,x):return reduce(xor,(cols[i] for i in bits(x)),0)
def pm(w,p):return mask(p[i] for i in bits(w))
def sign(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))
def hp(a,b):return par(((a>>12)&(b&MASK))^((b>>12)&(a&MASK)))
def mul(a,b):
    r,s=a;u,v=b;return r^u,s^v^par((r>>12)&(u&MASK))
def fapply(phi,r,s=0):
    v=reduce(mul,(phi[i] for i in bits(r)),(0,s));return v
def fcomp(f,g):return tuple(fapply(f,r,s) for r,s in g)
ID=tuple((1<<i,0) for i in range(N))
I=np.eye(N,dtype=np.int64); S=np.arange(M,dtype=np.int64);pc=np.array([par(i) for i in S],dtype=np.int64)
C=span(mask(v for v in range(8) if (v^u).bit_count()<=1) for u in range(8))
D=span(mask([u,u^(1<<p[0]),u^(1<<p[0])^(1<<p[1]),u^7]) for u,p in product(range(8),permutations(range(3))) if sign(p)*(-1)**par(u)==1)
G={(a^c)|((b^c)<<8)|((a^b^c)<<16) for a,b,c in product(C,C,D)}
ghash=sha256(b''.join(w.to_bytes(3,'little') for w in sorted(G))).hexdigest()
req(len(G)==M and ghash==cp10['input_Golay_sha256'],'retained_Golay')
B=sp.Matrix(cp9['new_Leech_basis']); BN=np.array(B.tolist(),dtype=np.int64); J=B.T*B/8; Back=cp9['hyperbolic_basis'];Bi=B.inv(); den=int(sp.ilcm(*[x.q for x in Bi])); Bin=np.array((Bi*den).tolist(),dtype=np.int64)
Jr=[mask(j for j in range(N) if int(J[i,j])&1) for i in range(N)]
def polar(a,b):return par(apply(Jr,a)&b)
Fwd=[mask(i for i,z in enumerate(Back[12:]+Back[:12]) if polar(1<<j,z)) for j in range(N)]; fw=np.array(Fwd,dtype=np.int64)
req(all(apply(Fwd,v)==1<<i for i,v in enumerate(Back)),'hyperbolic_basis_recovered')
def hyp(raw):
    a=np.asarray(raw,dtype=np.int64)@Bin.T;req(not np.any(a%den),'integral_quotient_input');return np.bitwise_xor.reduce(((a//den)&1)*fw,axis=-1)
def vp(w):return np.array([(w>>i)&1 for i in range(N)],dtype=np.int64)
base_raw=(BN@np.array([[(w>>j)&1 for w in Back] for j in range(N)],dtype=np.int64)).T
req(np.array_equal(hyp(base_raw),1<<np.arange(N)),'base_raw_labels',24)
raw=[]
for i,j in combinations(range(N),2):
    for s in (-1,1):raw.append(4*(I[i]+s*I[j]))
for w in sorted(G):
    if w.bit_count()!=8:continue
    ix=list(bits(w))
    for b in range(256):
        if par(b) or b&1:continue
        r=np.zeros(N,dtype=np.int64);r[ix]=[2*(1-2*(b>>k&1)) for k in range(8)];raw.append(r)
for w in sorted(G):
    r=np.ones(N,dtype=np.int64)-2*vp(w)
    for i in range(N):
        v=r.copy();v[i]*=-3
        if v[0]>0:raw.append(v)
raw=np.array(raw,dtype=np.int64); RR=hyp(raw); lookup={int(r):i for i,r in enumerate(RR)}
req(raw.shape==(98280,24) and len(lookup)==98280 and np.all(np.sum(raw*raw,axis=1)==32),'short_line_basis',98280)

def sparse_equal(a,b):
    d=(a-b).tocsr();d.eliminate_zeros();return not d.nnz
def pauli_vec(v,r,s=0):
    dest=S^(r&MASK);return v[dest]*(1-2*(pc[(r>>12)&dest]^s))
def signs_for(phi,labels):
    a=np.zeros(len(labels),dtype=np.int64);s=a.copy()
    for i,(r,z) in enumerate(phi):
        take=(labels>>i)&1;s^=take*(pc[(a>>12)&(r&MASK)]^z);a^=take*r
    return a,1-2*s

def build_spin(phi):
    # Primitive +1 common eigenspace, with transformed Z-generator signs.
    for j in range(M):
        v=np.zeros(M,dtype=np.int64);v[j]=1
        for r,s in phi[12:]:
            v+=pauli_vec(v,r,s)
            if not np.any(v):break
            v//=abs(int(np.gcd.reduce(v)))
        if np.any(v):break
    supp=np.flatnonzero(v); d=isqrt(int(v@v));req(d*d==int(v@v) and d>0,'spin_rational_norm')
    req(all(np.array_equal(pauli_vec(v,r,s),v) for r,s in phi[12:]),'origin_eigenvector',12)
    rr=np.empty((M,len(supp)),dtype=np.int64);vv=rr.copy();rr[0]=supp;vv[0]=v[supp]
    for j in range(1,M):
        b=j&-j;r,s=phi[b.bit_length()-1];rr[j]=rr[j^b]^(r&MASK);vv[j]=vv[j^b]*(1-2*(pc[(r>>12)&rr[j^b]]^s))
    T=csr_matrix((vv.ravel(),(rr.ravel(),np.repeat(S,len(supp)))),shape=(M,M));T.eliminate_zeros();return T,d

def verify_spin(T,d,phi,k):
    gram=T.T@T;req(sparse_equal(gram,d*d*speye(M,dtype=np.int64,format='csr')),k+'_spin_gram',M)
    for j,(r,s) in enumerate(phi):
        dest=S^(r&MASK); phase=1-2*(pc[(r>>12)&dest]^s)
        lhs=T[dest,:].multiply(phase[:,None]).tocsr()
        rhs=T[:,S^(1<<j)] if j<12 else T.multiply((1-2*((S>>(j-12))&1))[None,:]).tocsr()
        req(sparse_equal(lhs,rhs),k+'_spin_intertwining',M)

def normalize(T,d):
    T=T.tocsr();T.eliminate_zeros();g=int(np.gcd(d,np.gcd.reduce(T.data)));return csr_matrix((T.data//g,T.indices.copy(),T.indptr.copy()),shape=T.shape),d//g

def pauli_from_matrix(T,d):
    T=T.tocsc();T.eliminate_zeros();req(np.all(np.diff(T.indptr)==1) and np.all(abs(T.data)==d),'spin_cube_monomial')
    a=int(T.indices[0]);s=int(T.data[0]<0);b=mask(i for i in range(12) if int(T.data[1<<i]<0)!=s)
    req(np.array_equal(T.indices,S^a) and np.array_equal(T.data,d*(1-2*(pc[b&S]^s))),'spin_cube_Pauli_exact',M)
    return (a|(b<<12),s)

def pauli_left(T,r,s):
    dest=S^(r&MASK);phase=1-2*(pc[(r>>12)&dest]^s);return T[dest,:].multiply(phase[:,None]).tocsr()

# 1. Reconstruct CP12 matrices independently from the cube neighborhoods.
Os=[];phis=[];records=[];Tlist=[];Dlist=[]
for item in cp12['nearest_lattice_ops']:
    u=item['diagonal'];M8=np.zeros((8,8),dtype=np.int64)
    for v in (u,u^7):
        ix=[w for w in range(8) if (w^v).bit_count()<=1];H4=2*np.eye(4,dtype=np.int64)-1;H4[ix.index(v)]*=-1;M8[np.ix_(ix,ix)]=H4
    O=np.kron(np.eye(3,dtype=np.int64),M8);Os.append(O)
    req(np.array_equal(O,item['O2']),'nearest_matrix_exact_CP12')
    req(np.array_equal(O.T@O,4*I) and np.array_equal(O@O@O,8*I),'nearest_orthogonal_order3')
    req(not np.any((O@BN)%2),'lattice_integral_raw');lc=Bi*sp.Matrix(((O@BN)//2).tolist());req(all(v.q==1 for v in lc) and lc.det()==1,'lattice_automorphism')
    req(not np.any(base_raw@O.T%2),'quotient_images_integer');cols=list(map(int,hyp(base_raw@O.T//2)))
    req(len(ind(cols))==24 and all(not par((r>>12)&(r&MASK)) for r in cols),'quotient_singular_basis',24)
    req(all(hp(r,s)==int(i//12!=j//12 and i%12==j%12) for i,r in enumerate(cols) for j,s in enumerate(cols)),'quotient_polar_basis',576)
    phi=tuple((r,0) for r in cols);T,d=build_spin(phi);verify_spin(T,d,phi,'initial')
    # T^3 is a Pauli since the quotient action has order three. Calculate it
    # exactly. T^4 is a lift of the SAME O and has order three (T^12=I).
    cube,dc=normalize((T@T)@T,d**3);r3,s3=pauli_from_matrix(cube,dc)
    req(dc==1,'cube_normalized_integer');req(r3!=0 or s3!=0,'uncorrected_lift_order3_rejected');phi3=fcomp(phi,fcomp(phi,phi))
    req(all(phi3[i]==(1<<i,hp(r3,1<<i)) for i in range(N)),'cube_signed_action_matches',24)
    T4=pauli_left(T,r3,s3);phi4=fcomp(phi3,phi)
    verify_spin(T4,d,phi4,'corrected')
    cube4,dd=normalize((T4@T4)@T4,d**3);req(dd==1 and sparse_equal(cube4,speye(M,dtype=np.int64,format='csr')),'corrected_spin_order3',M)
    phis.append(phi4);Tlist.append(T4);Dlist.append(d)
    newraw=raw@O.T;req(not np.any(newraw%2),'all_short_images_integer');newraw//=2
    rnew=hyp(newraw);ix=np.array([lookup[int(r)] for r in rnew],dtype=np.int64)
    req(len(set(ix))==98280 and np.all(np.all(newraw==raw[ix],axis=1)|np.all(newraw==-raw[ix],axis=1)),'all_short_lines',98280)
    aa,sg=signs_for(phi4,RR);req(np.array_equal(aa,rnew),'all_short_quotient_action',98280)
    # Product covariance: geometric outer products and Pauli intertwiners
    # certify the 5 classical trilinear forms, as in CP05/10; sample VVV
    # coefficients directly and check all UVV raw outer-product registrations.
    req(np.all(np.sum(newraw*newraw,axis=1)==32),'UVV_norm_registration',98280)
    rng=np.random.default_rng(1400+u)
    for j in range(552):
        r=int(RR[j]);k=int(rng.integers(98280));s=int(RR[k]);t=r^s
        if t not in lookup:continue
        l=lookup[t];req(int(sg[j]*sg[k]*sg[l])*(1-2*par((int(rnew[j])>>12)&(int(rnew[k])&MASK)))==1-2*par((r>>12)&(s&MASK)),'VVV_nonzero_coefficient')
    req(int(np.trace(O))%2==0 and int(np.trace(O@O))%4==0 and int(T4.diagonal().sum())%d==0,'exact_trace_integrality');trO=int(np.trace(O))//2;trO2=int(np.trace(O@O))//4;trU=(trO*trO+trO2)//2
    trV=int(sg[ix==np.arange(len(ix))].sum());trS=int(T4.diagonal().sum())//d;trW=trS*trO;ch=trU+trV+trW-1
    req(ch in (782,53,-1),'order3_character_class')
    local_traces=[]
    for k in range(3):
        loc=np.flatnonzero(np.all(raw[:,:k*8]==0,axis=1)&np.all(raw[:,(k+1)*8:]==0,axis=1));req(len(loc)==120,'local_short_line_count')
        req(set(map(int,ix[loc]))==set(map(int,loc)),'local_short_lines_preserved',120)
        b=O[k*8:(k+1)*8,k*8:(k+1)*8];tr=int(np.trace(b))//2;tu=(tr**2+int(np.trace(b@b))//4)//2
        tv=int(sg[loc[ix[loc]==loc]].sum());local_traces.append([tu,tv,tu+tv])
    origin=T4[:,0].toarray().ravel();moved=fapply(phi4,cp10['source_xOmega'][0])
    req(moved[0] not in (0,cp10['source_xOmega'][0]),'leaves_four_group_normalizer')
    records.append({'diagonal':u,'O2':O.tolist(),'initial_cube_Pauli':[r3,s3],'order3_signed_generator_images':[list(x) for x in phi4],'spin_origin_numerator':origin.tolist(),'spin_denominator':d,'spin_nonzeros_per_column':int(np.diff(T4.tocsc().indptr)[0]),'short_sign_sha256':sha256(np.asarray(sg,dtype='<i8').tobytes()).hexdigest(),'xOmega_image':list(moved),'local_156_traces_U_V_total':local_traces,'trace':{'U':trU,'V':trV,'S':trS,'O':trO,'W':trW,'irreducible':ch,'class':{782:'3A',53:'3B',-1:'3C'}[ch]}})
    print('lift',u,'spin denominator',d,'cube',(r3,s3),'traces',records[-1]['trace'],flush=True)

# 2. Exact finite group of four lattice matrices. All representatives have
# denominator dividing two; this is established by exhaustive closure, not assumed.
I8=2*np.eye(8,dtype=np.int64);mats=[O[:8,:8] for O in Os]
def key(a):return tuple(map(int,a.ravel()))
def mm(a,b):
    c=a@b;req(not np.any(c%2),'small_group_integral_numerator');return c//2
identity=key(I8);sections={identity:ID};words={identity:()};groups={identity:I8};queue=[identity];defects=[]
for k in queue:
    a=groups[k];f=sections[k]
    for j,(b,g) in enumerate(zip(mats,phis)):
        c=mm(b,a);l=key(c);h=fcomp(g,f)
        if l not in groups:groups[l]=c;sections[l]=h;words[l]=(j,)+words[k];queue.append(l)
        else:
            target=sections[l];req(all(r==s for (r,_),(s,_) in zip(h,target)),'Schreier_same_quotient_action',24)
            # signed-map difference is right multiplication by conjugation
            # by a Pauli: solve hp(k,e_j) for the signs of h vs target.
            delta=mask(i for i,((_,x),(_,y)) in enumerate(zip(h,target)) if x!=y)
            r=(delta>>12)|((delta&MASK)<<12)
            req(all(fapply(target,1<<i,hp(r,1<<i))==h[i] for i in range(N)),'Schreier_defect_exact')
            defects.append(r)
req(len(queue)==96,'four_lattice_group_order')
K=ind(defects);old=-1
# Defects above are source-side; close their span under all quotient actions.
while old!=len(K):
    old=len(K);K=ind(K+[fapply(f,r)[0] for f in phis for r in K])
# Group of (O, signed Pauli automorphism) has kernel 2^rank.
noniso=next(((a,b) for a,b in combinations(K,2) if hp(a,b)),None)
negkey=key(-I8);req(negkey in groups,'minus_identity_generated')
negphi=sections[negkey];req(all(r==1<<i for i,(r,s) in enumerate(negphi)),'minus_identity_quotient_trivial')
negdelta=mask(i for i,(r,s) in enumerate(negphi) if s);neglabel=(negdelta>>12)|((negdelta&MASK)<<12)
neg_in_span=len(ind(K+[neglabel]))==len(K)
# If a non-isotropic pair occurs, its actual spin commutator is -I, so
# there is no further ambiguity from the scalar kernel. Otherwise report bounds.
spincentral=bool(noniso)
small_pair_order=96*(1<<len(K))*(2 if spincentral else 1)
small_griess_order=small_pair_order//(2 if spincentral and neg_in_span else 1) if spincentral else None

def order(a):
    b=I8.copy()
    for k in range(1,97):
        b=mm(a,b)
        if key(b)==identity:return k
    raise AssertionError('finite order')
orders={k:order(a) for k,a in groups.items()};hist=Counter(orders.values());two=[groups[k] for k,v in orders.items() if v in (1,2,4)]
twok={key(a) for a in two};req(len(two)==32 and all(key(mm(a,b)) in twok for a,b in product(two,repeat=2)),'normal_2_subgroup',1024)
center=[a for a in two if all(np.array_equal(a@b,b@a) for b in two)];req({key(a) for a in center}=={identity,negkey},'extraspecial_small_center')
req(all(np.array_equal(a@b,b@a) or np.array_equal(a@b,-b@a) for a,b in product(two,repeat=2)),'extraspecial_small_commutators',1024)
req(sum(orders[key(a)]==2 for a in two)==19,'plus_type_involutions');req(any(np.array_equal(a@b,-b@a) for a,b in product(two,repeat=2)),'small_derived_nontrivial')
# Normal Sylow 2 subgroup of index 3, split by first order-3 generator.
req(order(mats[0])==3,'small_split_complement')
print('four lattice group 96, phase rank',len(K),'nonisotropic',noniso,'neg label',neglabel,'in span',neg_in_span,'Griess order',small_griess_order,flush=True)

# 3. A faithful permutation model on three orthogonal E8 root systems.
# Raw roots are scaled by 2; norm^2=8 in these units. They span R24.
roots=[]
for i,j in combinations(range(8),2):
    for a,b in product((-2,2),repeat=2):
        r=np.zeros(8,dtype=np.int64);r[i]=a;r[j]=b;roots.append(tuple(r))
roots += [r for r in product((-1,1),repeat=8) if r.count(-1)%2==0]
R=np.kron(np.eye(3,dtype=np.int64),np.array(roots,dtype=np.int64));rl={tuple(x):i for i,x in enumerate(R)}
req(R.shape==(720,24) and len(rl)==720 and sp.Matrix(R.tolist()).rank()==24,'root_set_faithful')
def perm(O):
    out=R@O.T;req(not np.any(out%2),'root_images_integral');out//=2
    req(all(tuple(x) in rl for x in out),'root_set_preserved',720)
    return Permutation([rl[tuple(x)] for x in out])
P=[2*I[:,p] for p in cp9['lift_group_generators']]
rot=[]
for q in permutations(range(3)):
    for u in range(8):
        if sign(q)*(-1)**par(u)!=1:continue
        def vertex(v):return sum(((v>>i)&1)<<q[i] for i in range(3))^u
        rot.append(2*I[:,[8*q[j]+vertex(v) for j in range(3) for v in range(8)]])
req(len(rot)==24,'proper_cube_rotation_count')
req(all(any(np.array_equal(a@Os[0]@a.T,4*b) for b in Os) for a in rot),'diagonal_conjugation_orbit')
req(all(any(np.array_equal(a@Os[0]@a.T,4*b) for a in rot) for b in Os),'all_four_conjugates')
rootperms=[perm(a) for a in Os];rotperms=[perm(a) for a in rot];p576=[perm(a) for a in P];neg=perm(-2*I)
models={}
for name,gs in [('nearest_only',rootperms),('nearest_and_spatial',rootperms+rotperms),('coordinate_only',p576),('nearest_and_coordinate',rootperms+p576)]:
    gg=PermutationGroup(gs);n=int(gg.order());hasneg=bool(gg.contains(neg));co=n//(2 if hasneg else 1)
    models[name]={'Co0_order':n,'contains_minus_I':hasneg,'Co1_image_order':co,'root_orbit_sizes':sorted(map(len,gg.orbits())),'Qx_full_preimage_order':co*(1<<25),'stabilizer_orbit_sizes':[len(x) for x in gg.basic_orbits]}
    req(np.prod([len(x) for x in gg.basic_orbits],dtype=object)==n,'stabilizer_order_certificate')
req([m['Co0_order'] for m in models.values()]==[96,576,576,14155776],'root_group_orders')
# 4. A structural obstruction in the full algebra, including classical tau.
# Frame E_j/4; E_j are rank-8 coordinate projectors. U action OAO^T;
# all Pauli actions are identity on U, and classical tau fixes all diagonals.
F=[np.diag([int(i//8==j) for i in range(N)]) for j in range(3)]
for O in Os+rot+P:
    for A in F:
        out=O@A@O.T;req(any(np.array_equal(out,4*B0) for B0 in F),'three_frame_preserved')
# 4*e_j=e_j projectors normalization: e_j=A/4, e_j*e_j=e_j.
req(all(np.array_equal(4*A@B0,4*A if i==j else np.zeros_like(A)) for i,A in enumerate(F) for j,B0 in enumerate(F)),'frame_orthogonal_idempotents',9)
# Joint eigenvalues of L_(E_j/4), scaled by 32; classify U, V, W exactly.
peirce=Counter()
for i in range(N):
    for j in range(i,N):
        v=tuple(16*(int(i//8==k)+int(j//8==k)) for k in range(3));peirce[v]+=1
for v in raw:
    eig=tuple(int(v[k*8:(k+1)*8]@v[k*8:(k+1)*8]) for k in range(3));peirce[eig]+=1
for j in range(3):peirce[tuple(16 if j==k else 8 for k in range(3))]+=8*M
req(sum(peirce.values())==196884 and all(sum(v)==32 for v in peirce),'joint_eigenspace_dimension')
# The 1-eigenspaces are explicit copies of the classical 156-dimensional
# algebra on sqrt(2) E8. Check the root-label multiplication, including
# closure, the sign-gauge conversion, and vanishing cross-block products.
local=[];locsets=[]
for j in range(3):
    ix=np.flatnonzero(np.all(raw[:,:8*j]==0,axis=1)&np.all(raw[:,8*(j+1):]==0,axis=1));locsets.append(ix)
    req(len(ix)==120,'E8_local_line_count'); rr=raw[ix,8*j:8*j+8];root2={tuple(v//2) for v in rr}|{tuple(-v//2) for v in rr}
    req(root2==set(roots),'E8_root_registration_exact',240)
    labels=list(map(int,RR[ix])); basis=ind(labels);vs=span(basis);req(all(not par((r>>12)&(r&MASK)) for r in vs),'E8_quotient_totally_singular',len(vs))
    # A commuting involution basis splits the central extension on this
    # totally singular subspace. Store the signs to obtain trivial cocycle.
    gauge={0:0}
    for b in basis:
        gauge.update({r^b:mul((r,s),(b,0))[1] for r,s in list(gauge.items())})
    req(set(gauge)==vs,'E8_gauge_span')
    nonzero=0;zero=0
    for i,k in product(map(int,ix),repeat=2):
        r,s=int(RR[i]),int(RR[k]);q=r^s
        if i==k:continue
        dot=int(raw[i]@raw[k]);hit=q in lookup
        req(hit==(abs(dot)==16),'E8_short_product_matches_root_sum')
        if hit:
            t=lookup[q];v=raw[i]-(1 if dot>0 else -1)*raw[k]
            req(t in ix and (np.array_equal(raw[t],v) or np.array_equal(raw[t],-v)),'E8_root_product_closed')
            req(mul((r,gauge[r]),(s,gauge[s]))==(q,gauge[q]),'E8_root_product_trivial_gauge');nonzero+=1
        else:zero+=1
    local.append({'channel':j,'dimension':156,'short_lines':len(ix),'binary_quotient_rank':len(basis),'gauge_basis':basis,'root_label_signs':[[r,gauge[r]] for r in labels],'nonzero_distinct_ordered_products':nonzero,'zero_distinct_ordered_products':zero})
for a,b in combinations(locsets,2):
    for i,j in product(map(int,a),map(int,b)):
        req(int(RR[i])^int(RR[j]) not in lookup,'cross_E8_root_products_zero')
# CP10 extension breaks the frame and supplies all M24; verify directly.
p=cp10['M24_extension']['selected']['permutation'];req(all(pm(w,p) in G for w in G),'CP10_extension_code_preserving',4096)
req(not all(len({p[i]//8 for i in range(8*j,8*j+8)})==1 for j in range(3)),'CP10_breaks_three_frame')
pg=PermutationGroup([Permutation(q) for q in cp9['lift_group_generators']+[p]]);req(pg.order()==244823040,'M24_restored')
# 5. A finite faithful model for the action on the 468-dimensional local
# algebra: 496 explicit idempotents per block (240 root and 256 character).
# This is a restriction of the full group, not a faithful model of M.
UK=[(i,j) for i in range(N) for j in range(i,N) if i//8==j//8];UV=UK+[(int(i),) for ix in locsets for i in ix];ui={k:i for i,k in enumerate(UK)};vi={k[0]:i for i,k in enumerate(UV) if len(k)==1};SZ=len(UV);req(SZ==468,'local_algebra_dimension')
AX=[];axis_blocks=[];axis_types=[]
for j,ix in enumerate(locsets):
    start=len(AX);gs=dict(local[j]['root_label_signs']);basis=local[j]['gauge_basis']; coords={0:0}
    for i,b in enumerate(basis):coords.update({r^b:c|(1<<i) for r,c in list(coords.items())})
    for i in map(int,ix):
        v=raw[i];a=np.zeros(SZ,dtype=np.int64)
        for k,(l,m) in enumerate(UK):a[k]=v[l]*v[m]
        for s in (-1,1):
            w=a.copy();w[vi[i]]=32*s;AX.append(w);axis_types.append('root')
        # Root outer product is a local norm-four vector square. Products
        # of its two rank-one terms give idempotence by CP05 formulas.
        req(int(v@v)==32,'root_idempotent_norm')
    ss=np.zeros(SZ,dtype=np.int64)
    for i in range(8*j,8*j+8):ss[ui[i,i]]=4
    for x in range(256):
        a=ss.copy()
        for i in map(int,ix):r=int(RR[i]);a[vi[i]]=4*(-1)**(gs[r]^par(x&coords[r]))
        AX.append(a);axis_types.append('character')
    # The character idempotent squares reduce to the root sum and the
    # 56 ordered decompositions of each short label. The gauge then gives
    # the same square for every one of the 256 characters.
    req(np.array_equal(raw[ix].T@raw[ix],480*F[j]),'character_idempotent_matrix_sum')
    rset={int(RR[i]) for i in ix};req(all(sum((r^s) in rset for s in rset)==56 for r in rset),'character_idempotent_root_decompositions',120)
    axis_blocks.append(list(range(start,len(AX))))
AX=np.asarray(AX,dtype=np.int64);axlookup={tuple(row):i for i,row in enumerate(AX)}
req(AX.shape==(1488,468) and len(axlookup)==1488,'all_axis_vectors_distinct')
# These span the subalgebra: differences recover all V and sums recover
# all symmetric matrices by the pair roots e_i +/- e_j. Exact rank check
# on just the root-axis sums (360 rows, 108 columns).
req(sp.Matrix(AX[np.array([i for i,x in enumerate(axis_types) if x=='root' and i%2==0]),:len(UK)].tolist()).rank()==108,'root_axis_matrix_span')

def axisperm_scaled(A,scale,k):
    # A acts on column vectors. AX uses row vectors for storage.
    out=np.asarray(A@AX.T).T;req(not np.any(out%scale),k+'_integral');out//=scale
    req(all(tuple(row) in axlookup for row in out),k+'_preserved',len(AX));q=[axlookup[tuple(row)] for row in out];req(len(set(q))==len(AX),k+'_bijective');return Permutation(q)

def local_lattice_action(O,phi):
    A=np.zeros((SZ,SZ),dtype=np.int64)
    for j,(a,b) in enumerate(UK):
        mat=np.outer(O[:,a],O[:,b]);mat=mat if a==b else mat+mat.T
        req(all(mat[i,k]==0 for i in range(N) for k in range(N) if i//8!=k//8),'local_U_supported')
        A[:len(UK),j]=[mat[i,k] for i,k in UK]
    ix=np.concatenate(locsets);new,sg=signs_for(phi,RR[ix]);
    for j,r,s in zip(ix,new,sg):A[vi[lookup[int(r)]],vi[int(j)]]=4*s
    return csr_matrix(A)

near_axes=[axisperm_scaled(local_lattice_action(O,f),4,'nearest_axes') for O,f in zip(Os,phis)]
coord_axes=[]
for O,r in zip(P,cp9['extraspecial_lifts']):
    f=tuple((int(a),0) for a in r['quotient_columns']);req(np.array_equal(hyp(base_raw@O.T//2),[x[0] for x in f]),'coordinate_axes_quotient')
    coord_axes.append(axisperm_scaled(local_lattice_action(O,f),4,'coordinate_axes'))
pauli_axes=[]
for i in range(N):
    s=np.ones(SZ,dtype=np.int64)
    for k,j in vi.items():s[j]=(-1)**hp(1<<i,int(RR[k]))
    pauli_axes.append(axisperm_scaled(csr_matrix(np.diag(s)),1,'Pauli_axes'))
# Reconstruct classical tau on these 468 basis vectors from CP10's
# stored Parker source dictionary. No full-size triality matrix is needed.
GB=cp10['code_basis'];CW=[apply(GB,i) for i in range(M)];cwi={w:i for i,w in enumerate(CW)};Xi=list(map(tuple,cp10['source_xi_signed_labels']));Xom=tuple(cp10['source_xOmega']);Xd=list(map(tuple,cp10['source_xd_signed_labels']))
def xdelt(w):return reduce(mul,(Xi[i] for i in bits(w)),(0,0))
TA=np.zeros((SZ,SZ),dtype=np.int64)
for i in range(N):TA[ui[i,i],ui[i,i]]=8
for j in range(3):
    for i,k in combinations(range(8*j,8*j+8),2):
        a=ui[i,k];r=xdelt((1<<i)^(1<<k));v=vi[lookup[r[0]]];w=vi[lookup[mul(Xom,r)[0]]];req(r[1]==0 and mul(Xom,r)[1]==0,'tau_local_pair_sign')
        TA[v,a]=8;TA[w,a]=-8;TA[v,v]=4;TA[w,v]=4;TA[a,v]=4;TA[a,w]=4;TA[v,w]=-4;TA[w,w]=-4
    w=255<<(8*j);d=cwi[w];ix=list(bits(w));ds=[mask(ix[i] for i in bits(b)) for b in range(256) if not par(b) and not b&128];ids=[];signs=[]
    for v in ds:
        r=mul(mul(Xom if v.bit_count()//2&1 else (0,0),Xd[d]),xdelt(v));ids.append(vi[lookup[r[0]]]);signs.append((-1)**r[1])
    mat=np.asarray([[signs[i]*(-1)**(v.bit_count()//2+par(v&z))*signs[k] for k,z in enumerate(ds)] for i,v in enumerate(ds)],dtype=np.int64);TA[np.ix_(ids,ids)]=mat
metric=np.array([2 if i!=j else 1 for i,j in UK]+[1]*360,dtype=np.int64)
req(np.array_equal(TA@TA@TA,512*np.eye(SZ,dtype=np.int64)) and np.array_equal(TA.T@(metric[:,None]*TA),64*np.diag(metric)),'restricted_tau_exact_order_metric')
tauaxes=axisperm_scaled(csr_matrix(TA),8,'tau_axes')
print('1488 idempotents invariant; computing finite restriction group orders',flush=True)
axis_groups={}
for name,ggs in [('nearest_only',near_axes),('with_576',near_axes+coord_axes),('with_Qx',near_axes+coord_axes+pauli_axes),('with_tau',near_axes+coord_axes+pauli_axes+[tauaxes])]:
    gg=PermutationGroup(ggs)
    if name=='with_tau':
        axis_groups[name]={'order':None,'orbits':sorted(map(len,gg.orbits())), 'lower_bound':axis_groups['with_Qx']['order'], 'reason':'full stabilizer-chain order not computed; proper-frame obstruction independent of this order'}
    else:
        o=int(gg.order());os=[len(x) for x in gg.basic_orbits];req(np.prod(os,dtype=object)==o,'axis_image_stabilizer_order');axis_groups[name]={'order':o,'factorization':{str(k):int(v) for k,v in sp.factorint(o).items()},'orbits':sorted(map(len,gg.orbits())),'stabilizer_orbit_sizes':os}
    print(name,axis_groups[name],flush=True)
# Full group order with tau is deliberately not asserted.
axis_data={'axis_count':len(AX),'axes_per_channel':496,'root_idempotents_per_channel':240,'character_idempotents_per_channel':256,'algebra_spanned_dimension':468,'groups':axis_groups,'scope':'Exact image on the direct sum of three 156-dimensional subalgebras, not full group order after adding tau. The kernel on the remaining Griess dimensions is not calculated.'}

result={'axis_restriction':axis_data,'scope':'CP14 nearest sextet lifts and subgroup growth, conditional on classical Griess algebra. No native continuous derivation or novelty claim.', 'inputs':{f:sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES},'Golay_sha256':ghash,'lifts':records,'four_lattice_group':{'order':96,'order_histogram':dict(hist),'two_subgroup_order':32,'center_order':2,'structure':'extraspecial plus-type 2^(1+4) semidirect C3','phase_kernel_rank_signed_action':len(K),'phase_kernel_basis':K,'phase_nonisotropic_witness':noniso,'minus_I_section_Pauli':neglabel,'minus_I_scalar_spin_possible':neg_in_span,'scalar_minus_spin_proved':spincentral,'four_lift_group_order_if_certified':small_griess_order,'pair_group_order_if_certified':small_pair_order if spincentral else None},'faithful_root_permutation_groups':models,'E8_subalgebras':local,'frame':{'three_idempotents':'E_j/4, rank-8 block projectors','preserved_by':'four nearest lifts, spatial and 576 coordinate lifts, all Qx, classical tau','proper_Monster_obstruction':'invariant traceless 2-plane within irreducible 196883-module; also explicit CP10 permutation moving frame','joint_eigenvalue_multiplicities_scaled_32':{','.join(map(str,k)):v for k,v in sorted(peirce.items())},'CP10_extension_moved_coordinate_count':sum(i!=j for i,j in enumerate(p)),'CP10_extension_crossed_channel_count':sum(i//8!=j//8 for i,j in enumerate(p)),'restored_coordinate_group_order':int(pg.order()),'M24_stabilizer_orbit_sizes':[len(x) for x in pg.basic_orbits]},'checks':dict(checks)}
(ROOT/'monster_nearest_lift_results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('SUCCESS',models,'peirce',peirce,flush=True)
