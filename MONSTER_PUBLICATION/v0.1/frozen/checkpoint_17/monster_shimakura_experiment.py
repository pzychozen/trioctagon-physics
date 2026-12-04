"""Exact CP15 comparison with Shimakura Proposition 2.5, using retained axes."""
from itertools import combinations, product
from functools import reduce
from operator import xor
from collections import Counter
from pathlib import Path
import hashlib,json,math
import numpy as np
import monster_frame_order_experiment as cp
ROOT=Path(__file__).resolve().parent
old=json.loads((ROOT/'monster_frame_order_results.json').read_text()); S=old['structure']; GEN=cp.GEN
checks=Counter()
def req(v,k,n=1):
    assert v,k
    checks[k]+=n
def bits(x):
    x=int(x)
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b
def par(x):return int(x).bit_count()&1
def app(c,x):return reduce(xor,(int(c[i]) for i in bits(x)),0)
def basis(xs):
    piv={};out=[]
    for v in xs:
        x=int(v)
        while x:
            k=x.bit_length()-1
            if k in piv:x^=piv[k]
            else:piv[k]=x;out.append(int(v));break
    return out
def lin(xs,ys,n):
    piv={}
    for x,y in zip(xs,ys):
        x,y=int(x),int(y)
        while x:
            k=x.bit_length()-1
            if k in piv:a,b=piv[k];x^=a;y^=b
            else:piv[k]=(x,y);break
        if not x:assert not y
    assert len(piv)==n
    def ev(x):
        y=0
        while x:a,b=piv[x.bit_length()-1];x^=a;y^=b
        return y
    return [ev(1<<i) for i in range(n)]
def solve(rows,n):
    piv={}
    for row in rows:
        x=row&((1<<n)-1);y=row>>n&1
        while x:
            k=x.bit_length()-1
            if k in piv:a,b=piv[k];x^=a;y^=b
            else:piv[k]=(x,y);break
        if not x and y:return None,len(piv)
    z=0
    for k in sorted(piv):
        x,y=piv[k]
        if y^par(x&z):z|=1<<k
    return z,len(piv)
def qstd(a):return par((a&31)&(a>>5))
req(hashlib.sha256(GEN.astype('<i2').tobytes()).hexdigest()==old['generator_sha256'],'CP15_generator_hash')
point=np.asarray(S['GF2_5_point_labels'])[np.asarray(S['block_systems']['31']['axis_to_block'])]
ch=np.repeat(np.arange(3),496); labels=np.zeros(1488,dtype=np.int64);detail=[]
for j in range(3):
    ix=np.flatnonzero(ch==j);v=cp.AX[ix];gram=(v*cp.metric)@v.T
    req(set(np.unique(gram))=={0,256,2048} and np.all(np.diag(gram)==2048),'axis_Gram',496**2)
    mat=gram==256;rows=[sum(1<<i for i in np.flatnonzero(row).tolist()) for row in mat]
    ib=basis(rows);req(len(ib)==10,'Gram_rank');bi=[rows.index(r) for r in ib]
    loc=[sum(int(mat[i,k])<<t for t,k in enumerate(bi)) for i in range(496)]
    inv=lin([loc[i] for i in bi],[1<<i for i in range(10)],10)
    coeff=[app(inv,a) for a in range(1024)]
    def bil(a,b):return par(coeff[a]&b)
    def q(a):
        c=coeff[a];return (c.bit_count()+sum(int(mat[bi[i],bi[k]]) for i,k in combinations(bits(c),2)))&1
    qs=[q(a) for a in range(1024)]
    req(len(set(loc))==496 and all(qs[a] for a in loc) and sum(qs)==496,'nonsingular_labels',1024)
    req(all(bil(loc[i],loc[k])==int(mat[i,k]) for i,k in product(range(496),repeat=2)),'polar_Gram',496**2)
    fibres={a:[loc[k] for k in range(496) if point[ix[k]]==a] for a in range(1,32)}
    diffs=set().union(*(set(x^y for x in f for y in f) for f in fibres.values()))
    req(len(diffs)==32 and len(basis(sorted(diffs)))==5 and all(not qs[x] for x in diffs),'singular_5space',32)
    p=[]
    for i in range(5):
        cand=[a for a in diffs if all(bil(a,f[0])==(b>>i&1) for b,f in fibres.items())]
        req(len(cand)==1,'dual_point_basis');p.append(cand[0])
    req(all(bil(p[i],a)==(b>>i&1) for i in range(5) for b,f in fibres.items() for a in f),'point_pairing',496*5)
    d=[]
    for i in range(5):
        cand=[a for a in range(1024) if not qs[a] and all(bil(a,p[k])==int(i==k) for k in range(5)) and all(not bil(a,c) for c in d)]
        req(bool(cand),'singular_complement');d.append(cand[0])
    def enc(a):return sum(bil(a,c)<<i for i,c in enumerate(d+p))
    req(all(qs[a]==qstd(enc(a)) for a in range(1024)) and len({enc(a) for a in range(1024)})==1024,'Witt_isometry',1024)
    labels[ix]=[enc(a) for a in loc];req(np.array_equal(labels[ix]>>5,point[ix]),'CP15_projection',496)
    detail.append(dict(channel=j,Gram_basis_axis_ids=[int(ix[k]) for k in bi],singular_basis_pairing_coords=p,dual_basis_pairing_coords=d))
print('quadratic spaces reconstructed',flush=True)
pairs=list(combinations(range(5),2))
altbasis=[[((1<<b) if i==a else (1<<a) if i==b else 0) for i in range(5)] for a,b in pairs]
def alt_cols(m):return [reduce(xor,(altbasis[k][i] for k in bits(m)),0) for i in range(5)]
def mask_alt(c):
    assert all(not (c[i]>>i&1) for i in range(5)) and all((c[i]>>j&1)==(c[j]>>i&1) for i,j in pairs)
    return sum((c[i]>>j&1)<<k for k,(i,j) in enumerate(pairs))
def actions(labels):
    ret=[]
    for g in GEN:
        out=[];ds=[];es=[];perm=[]
        for j in range(3):
            ix=np.flatnonzero(ch==j);target=ch[g[ix]];assert len(set(target))==1;perm.append(int(target[0]))
            M=lin(labels[ix],labels[g[ix]],10); tab=[app(M,a) for a in range(1024)]
            req(np.array_equal(np.asarray(tab)[labels[ix]],labels[g[ix]]),'axis_action',496)
            req(all(qstd(a)==qstd(tab[a]) for a in range(1024)),'orthogonal_action',1024)
            assert all(M[i]<32 for i in range(5))
            A=M[:5];D=[v>>5 for v in M[5:]];B=[v&31 for v in M[5:]]
            assert all(par(A[i]&D[k])==int(i==k) for i,k in product(range(5),repeat=2))
            Ai=lin(A,[1<<i for i in range(5)],5)
            E=[app(Ai,v) for v in B];es.append(mask_alt(E));ds.append(D);out.append(M)
        req(ds[0]==ds[1]==ds[2],'common_GL5');ret.append(dict(permutation=perm,D=ds[0],E=es,matrices=out))
    return ret
acts=actions(labels)
def congr(D,F):
    Dt=[sum((D[k]>>i&1)<<k for k in range(5)) for i in range(5)]
    return [app(Dt,app(F,d)) for d in D]
rows=[]
for a in acts:
    Et=reduce(xor,a['E']); cols=[(1<<i)^mask_alt(congr(a['D'],F)) for i,F in enumerate(altbasis)]
    rows += [sum((cols[i]>>k&1)<<i for i in range(10))|((Et>>k&1)<<10) for k in range(10)]
F,rank=solve(rows,10);req(F is not None,'complement_gauge_solution');fc=alt_cols(F)
for i in np.flatnonzero(ch==0):labels[i]^=app(fc,int(labels[i])>>5)
acts=actions(labels);req(all(reduce(xor,a['E'])==0 for a in acts),'Shimakura_shear_sum',len(acts))
print('matched exact shear model',F,rank,flush=True)
# Exact full code S={(x1,y),(x2,y),(x1+x2,y)}.
t=np.asarray([(x|(y<<5),z|(y<<5),(x^z)|(y<<5)) for x,z,y in product(range(32),repeat=3)],dtype=np.int64)
q=np.asarray([qstd(a) for a in range(1024)]);w=np.asarray([0 if not a else 1 if q[a] else 2 for a in range(1024)])
req(len(np.unique(t[:,0]+(t[:,1]<<10)+(t[:,2]<<20)))==32768,'dimension_15')
req(not np.any(np.sum(q[t],axis=1)%2),'totally_singular',32768)
weights=Counter(map(int,np.sum(w[t],axis=1)));patterns=Counter(','.join(map(str,ws)) for ws in np.sort(w[t],axis=1))
req(min(k for k in weights if k)==4,'minimum_weight_four')
def valid(t):return ((t[:,0]>>5)==(t[:,1]>>5))&((t[:,1]>>5)==(t[:,2]>>5))&(((t[:,0]^t[:,1]^t[:,2])&31)==0)
for a in acts:
    out=np.zeros_like(t)
    for i in range(3):out[:,a['permutation'][i]]=np.asarray([app(a['matrices'][i],b) for b in range(1024)])[t[:,i]]
    req(np.all(valid(out)),'glued_subspace_preservation',32768)
gl=math.prod(32-2**i for i in range(5));order=2**20*gl*6;req(order==old['with_tau']['order'],'stabilizer_order')
counts={'vacuum':468,'220':patterns['0,2,2']*64,'211':patterns['1,1,2']*8};req(counts=={'vacuum':468,'220':5952,'211':190464} and sum(counts.values())==196884,'weight_two_dimensions')
bad=t.copy();bad[:,0]^=np.asarray([app(altbasis[0],y) for y in range(32)])[bad[:,0]>>5];badcount=int(np.count_nonzero(~valid(bad)));req(badcount==24576,'single_shear_negative_control')
rk=len(basis([int(cp.RR[i]) for ix in cp.locsets for i in ix]))
# Quantum stabilizer interpretation of the same binary quadratic space.
# Pair label (x,y) denotes real Pauli X^x Z^y, squares (-1)^(x dot y).
# Use 5 qubits per block. S has 15 independent generators:
# 10 even-X pair generators and 5 repeated-Z generators.
pauli=[]
for j in range(5):
    pauli.extend([((1<<j)|(1<<(5+j)),0),((1<<j)|(1<<(10+j)),0),(0,(1<<j)|(1<<(5+j))|(1<<(10+j)))])
req(len(basis([x|(y<<15) for x,y in pauli]))==15,'Pauli_stabilizer_rank')
req(all(not par((x&v)^(y&u)) for (x,y),(u,v) in combinations(pauli,2)),'Pauli_commuting_pairs',105)
# Integer numerators of normalized state (norm 32): |even> on each triple.
state=np.zeros(32768,dtype=np.int8)
for x,z in product(range(32),repeat=2):state[x|(z<<5)|((x^z)<<10)]=1
idx=np.arange(32768,dtype=np.int64);par5=np.array([par(a) for a in range(32768)],dtype=np.int8)
req(int(state.astype(np.int64)@state.astype(np.int64))==1024,'stabilizer_norm_square')
for x,y in pauli:
    req(np.array_equal(state,(1-2*par5[y&(idx^x)])*state[idx^x]),'Pauli_stabilizer_state',32768)
# In the all-Hadamard basis, state is sum |y,y,y>/sqrt(32).
# Verify exact unnormalized Walsh transform.
walsh=state.astype(np.int64)
for k in range(15):
    v=walsh.reshape(-1,2,1<<k);a=v[:,0,:].copy();b=v[:,1,:].copy();v[:,0,:]=a+b;v[:,1,:]=a-b
hstate=np.zeros_like(state)
for y in range(32):hstate[y|(y<<5)|(y<<10)]=1
req(np.array_equal(walsh,1024*hstate.astype(np.int64)),'exact_Walsh_state',32768)
# In this basis each alternating shear is a product of CZ gates. A shared
# invertible D acts by t -> Dt, followed by the recorded block permutation.
# Check the lifted signed permutation on the entire state for each generator.
for a in acts:
    dest=np.zeros_like(idx);sg=np.zeros(len(idx),dtype=np.int8)
    for j in range(3):
        word=(idx>>(5*j))&31;Dtab=np.array([app(a['D'],b) for b in range(32)])
        dest|=Dtab[word]<<(5*a['permutation'][j])
        for k in bits(a['E'][j]):
            u,v=pairs[k];sg^=((word>>u)&(word>>v)&1).astype(np.int8)
    req(len(np.unique(dest))==32768,'Clifford_lift_bijection',32768)
    out=np.zeros_like(hstate);out[dest]=(1-2*sg)*hstate
    req(np.array_equal(out,hstate),'Clifford_state_preservation',32768)
# An isolated phase shear, lacking the cancellation across blocks, changes 8 of 32 terms.
sg=((idx&1)*((idx>>1)&1)).astype(np.int8)
req(np.count_nonzero((1-2*sg)*hstate!=hstate)==8,'quantum_single_shear_rejected',8)
quantum=dict(qubits=15,stabilizer_generators=len(pauli),commuting_pairs=105,computational_basis_nonzero_amplitudes=1024,computational_basis_amplitude='1/32',hadamard_basis_nonzero_amplitudes=32,hadamard_basis_amplitude='1/sqrt(32)',generator_lifts_verified=35,scope='15-qubit stabilizer-state realization of the recovered binary matrix model; not a quantum implementation of Griess multiplication or the Monster.')
r=dict(scope='Exact comparison of CP15 restricted permutation image with Shimakura Proposition 2.5 matrix group; no full VOA identification or full-action kernel proof.',inputs={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ('monster_frame_order_results.json','monster_frame_order_experiment.py')},quadratic_coordinates=labels.tolist(),channel_details=detail,gauge=dict(total_shear=F,rank=rank,applied_to_channel=0),generator_actions=acts,weight_distribution=dict(weights),pattern_distribution=dict(patterns),weight_two_dimensions=counts,restriction_group_order=order,restriction_extension_split=True,conditional_full_frame_stabilizer_order=order*2**15,local_Pauli_span_rank=rk,extraspecial_kernel_on_restriction_order=2**(25-rk),negative_control_rejected=badcount,quantum_stabilizer=quantum,checks=dict(checks))
(ROOT/'monster_shimakura_results.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
print('PASS', {k:v for k,v in r.items() if k not in ('quadratic_coordinates','generator_actions','channel_details','inputs')},flush=True)
