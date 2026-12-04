"""CP15: complete CP14 restriction order; deterministic Schreier certificate.
CP14 inputs preserved; no repo writes. NumPy, SciPy, SymPy.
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
FILES=['monster_symmetry_lift_results.json','monster_triality_results.json','monster_reconnection_results.json','monster_nearest_lift_results.json']
cp9,cp10,cp12,cp14=[json.loads((ROOT/f).read_text()) for f in FILES]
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

# Recover exact CP14 signed lifts (not reselecting spin signs).
Os=[np.array(r['O2'],dtype=np.int64) for r in cp14['lifts']]
phis=[tuple(map(tuple,r['order3_signed_generator_images'])) for r in cp14['lifts']]
for O,f,r in zip(Os,phis,cp12['nearest_lattice_ops']):
    req(np.array_equal(O,r['O2']),'nearest_registered')
    req(np.array_equal(hyp(base_raw@O.T//2),[x[0] for x in f]),'nearest_quotient')
    req(fcomp(f,fcomp(f,f))==ID,'nearest_signed_cube')
P=[2*I[:,p] for p in cp9['lift_group_generators']]
F=[np.diag([int(i//8==j) for i in range(N)]) for j in range(3)]
local=cp14['E8_subalgebras'];locsets=[]
for j in range(3):
    ix=np.flatnonzero(np.all(raw[:,:8*j]==0,axis=1)&np.all(raw[:,8*(j+1):]==0,axis=1));locsets.append(ix)
    req(len(ix)==120,'local_short_lines')
    gauge={0:0}
    for b in local[j]['gauge_basis']:
        gauge.update({r^b:mul((r,s),(b,0))[1] for r,s in list(gauge.items())})
    req(len(gauge)==256 and all(gauge[r]==s for r,s in local[j]['root_label_signs']),'gauge_rebuilt')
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

# Store the reconstructed permutations for the exact group calculation.
GEN=np.array([g.array_form for g in near_axes+coord_axes+pauli_axes+[tauaxes]],dtype=np.int16)
print('reconstructed',GEN.shape,flush=True)

# Exact array-based Schreier-Sims. All added strong generators are explicit
# Schreier residues, so they lie in the original group. Final exhaustive
# sifting of every Schreier generator proves the chain complete.
def exact_chain(gens, initial_base=(), verbose=False):
    n=gens.shape[1]; identity=np.arange(n,dtype=np.int16)
    strong=[g.copy() for g in gens if not np.array_equal(g,identity)]
    keys={g.tobytes() for g in strong};base=list(initial_base); added=0; passes=0
    if not base:base=[int(np.flatnonzero(strong[0]!=identity)[0])] if strong else []
    def make_levels():
        levels=[];inds=list(range(len(strong)))
        for b in base:
            gs=np.array([strong[i] for i in inds],dtype=np.int16).reshape(-1,n)
            pos=np.full(n,-1,dtype=np.int32); pos[b]=0;points=[b]; reps=[identity]
            for i,x in enumerate(points):
                for g in gs:
                    y=int(g[x])
                    if pos[y]<0:
                        pos[y]=len(points);points.append(y);reps.append(g[reps[i]])
            reps=np.array(reps,dtype=np.int16)
            inv=np.argsort(reps,axis=1).astype(np.int16)
            levels.append((gs,pos,np.array(points),reps,inv))
            inds=[i for i in inds if strong[i][b]==b]
        return levels,inds
    def sift_batch(H,start,levels):
        for k in range(start,len(base)):
            if not len(H):return None
            _,pos,_,_,inv=levels[k];where=pos[H[:,base[k]]];fail=np.flatnonzero(where<0)
            if len(fail):return H[fail[0]].copy(),k
            H=inv[where[:,None],H]
            H=H[np.any(H!=identity,axis=1)]
        if len(H):return H[0].copy(),len(base)
        return None
    while True:
        passes+=1
        levels,left=make_levels()
        if left:
            h=strong[left[0]];base.append(int(np.flatnonzero(h!=identity)[0]));continue
        failure=None; tests=0
        # deepest levels first so sifting detects missing upper-level transversals
        for k in range(len(base)-1,-1,-1):
            gs,pos,points,reps,inv=levels[k]
            for g in gs:
                for s in range(0,len(points),128):
                    sl=slice(s,s+128);H=inv[pos[g[points[sl]]][:,None],g[reps[sl]]];tests+=len(H)
                    H=H[np.any(H!=identity,axis=1)]
                    failure=sift_batch(H,k+1,levels)
                    if failure:break
                if failure:break
            if failure:break
        if failure is None:
            sizes=[len(x[2]) for x in levels]; order=int(np.prod(sizes,dtype=object))
            assert all(sift_batch(g.reshape(1,n),0,levels) is None for g in gens)
            return dict(order=order,base=base,orbit_sizes=sizes,added_generators=added,strong_generator_count=len(strong),passes=passes,final_schreier_tests=tests),np.array(strong,dtype=np.int16)
        h,k=failure
        assert h.tobytes() not in keys and np.array_equal(h[base[:k]],np.array(base[:k],dtype=np.int16))
        keys.add(h.tobytes());strong.append(h);added+=1
        if k==len(base):base.append(int(np.flatnonzero(h!=identity)[0]))
        if verbose and added%5==0:print('chain progress',added,'base',base,'sizes',[len(x[2]) for x in levels],flush=True)

def quotient(gens, labels):
    labels=np.asarray(labels);_,idx,ids=np.unique(labels,return_index=True,return_inverse=True)
    q=ids[gens[:,idx]].astype(np.int16)
    assert all(np.array_equal(ids[g],h[ids]) for g,h in zip(gens,q))
    return q,ids

def analyze_structure(gens, post, strong):
    n=gens.shape[1]
    gp=PermutationGroup([Permutation(x.tolist()) for x in gens])
    # The completed chain has base 0 first; its level-one stabilizer is
    # generated by precisely the strong generators fixing 0.
    assert post['base'][0]==0
    stab=PermutationGroup([Permutation(x.tolist()) for x in strong if x[0]==0])
    systems={}
    for orb in stab.orbits():
        x=min(orb)
        if x==0:continue
        b=gp.minimal_block([0,x]);k=len(set(b));systems.setdefault(k,b)
    req(set(systems)=={1,3,31,93},'block_system_sizes')
    qs={}; ids={}; details={}
    for k in (3,31,93):
        q,lab=quotient(gens,systems[k]);qs[k]=q;ids[k]=lab
        req(all(np.bincount(lab)==n//k),'equal_fibre_size',k)
        r,_=exact_chain(q);req(post['order']%r['order']==0,'quotient_order_divides')
        details[str(k)]={'fibre_size':n//k,'order':r['order'],'kernel_order':post['order']//r['order'],'chain':r,'axis_to_block':lab.tolist()}
    req(details['3']['order']==6 and details['31']['order']==9999360 and details['93']['order']==59996160,'quotient_orders',3)
    # The 93 blocks are exactly intersections of the 3- and 31-block systems.
    pairs=list(zip(ids[3].tolist(),ids[31].tolist())); req(len(set(pairs))==93,'all_channel_bundle_pairs',93)
    req(len(set(zip(ids[93].tolist(),pairs)))==93,'93_is_common_refinement',93)
    req(details['93']['order']==details['3']['order']*details['31']['order'],'direct_product_quotient_order')
    # Identify the 31-point action as GL(5,2), not merely by its order.
    # Find the invariant projective lines: the unique tested orbit on triples
    # of size 155 with every unordered pair in exactly one triple.
    q=qs[31]; alltr=set(combinations(range(31),3)); hist=[]; steiner=[]
    while alltr:
        t=min(alltr); orb={t};todo=[t]
        for u in todo:
            for g in q:
                v=tuple(sorted(int(g[i]) for i in u))
                if v not in orb:orb.add(v);todo.append(v)
        alltr-=orb;hist.append(len(orb))
        if len(orb)==155:
            pcnt=Counter(p for u in orb for p in combinations(u,2))
            if len(pcnt)==465 and set(pcnt.values())=={1}:steiner.append(orb)
    req(len(steiner)==1,'invariant_line_system')
    lines=sorted(steiner[0]); add=np.zeros((32,32),dtype=np.int16)
    add[31,:]=np.arange(32);add[:,31]=np.arange(32)
    for a in range(31):add[a,a]=31
    for t in lines:
        a,b,c=t
        for x,y,z in [(a,b,c),(a,c,b),(b,c,a)]:add[x,y]=add[y,x]=z
    req(np.array_equal(add,add.T),'addition_commutative');req(all(np.array_equal(add[add[a,b]],add[a,add[b]]) for a,b in product(range(32),repeat=2)),'addition_associative',32**3)
    # Explicit vector-space coordinates via successive independent elements.
    lab={31:0};basis=[]
    for a in range(31):
        if a not in lab:
            bit=1<<len(basis);basis.append(a);lab.update({int(add[a,b]):c|bit for b,c in list(lab.items())})
    req(len(basis)==5 and len(lab)==32,'five_dimensional_space')
    V=np.array([lab[i] for i in range(32)],dtype=np.int16)
    req(np.array_equal(V[add],V[:,None]^V[None,:]),'addition_binary_coordinates',1024)
    for g in q:
        g=np.r_[g,31];req(np.array_equal(g[add],add[g[:,None],g[None,:]]),'quotient_linearity',1024)
    gl=int(np.prod([32-(1<<j) for j in range(5)],dtype=object));req(gl==details['31']['order'],'full_GL5_order')
    # A faithful combined action, with the quotient base first, exposes the
    # exact kernel as the stabilizer of every quotient point.
    combined=np.concatenate((qs[93],gens+93),axis=1).astype(np.int16)
    qbase=details['93']['chain']['base']; full,sg=exact_chain(combined,qbase)
    req(full['order']==post['order'],'combined_action_same_order');req(full['base'][:len(qbase)]==qbase,'quotient_base_retained')
    kk=sg[np.all(sg[:,qbase]==np.array(qbase),axis=1)];req(len(kk)>0 and np.all(kk[:,:93]==np.arange(93)),'kernel_generators_fix_quotient')
    kg=kk[:,93:]-93;ident=np.arange(n,dtype=np.int16)
    req(all(np.array_equal(g[g],ident) for g in kg),'kernel_generator_involutions',len(kg))
    req(all(np.array_equal(g[h],h[g]) for g,h in combinations(kg,2)),'kernel_commutation',len(kg)*(len(kg)-1)//2)
    kernel,_=exact_chain(kg);req(kernel['order']==1048576==details['93']['kernel_order'],'kernel_order')
    return {'block_systems':details,'stabilizer_0_orbits':sorted(map(len,stab.orbits())),'31_point_triple_orbits':sorted(hist),'lines':lines,'GF2_5_basis_points':basis,'GF2_5_point_labels':V.tolist(),'quotient_structure':'GL(5,2) x S3','kernel_structure':'elementary abelian 2^20','combined_chain':full,'kernel_chain':kernel,'kernel_generators_count':len(kg),'extension_splitting':'not determined'}

if __name__=='__main__':
    pre,pre_s=exact_chain(GEN[:-1]);req(pre['order']==cp14['axis_restriction']['groups']['with_Qx']['order'],'CP14_pre_tau_order')
    print('pre',pre,flush=True)
    post,post_s=exact_chain(GEN,verbose=True)
    print('post',post,flush=True)
    structure=analyze_structure(GEN,post,post_s)
    print('structure',structure['quotient_structure'],structure['kernel_structure'],flush=True)
    data={'structure':structure,'pre_tau':pre,'with_tau':post,'factorization':{str(k):int(v) for k,v in sp.factorint(post['order']).items()},'scope':'Faithful image on the 468-dimensional CP14 restriction, not the full Monster subgroup.', 'inputs':{f:sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES},'generator_sha256':sha256(GEN.astype('<i2').tobytes()).hexdigest(),'checks':dict(checks)}
    (ROOT/'monster_frame_order_results.json').write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
