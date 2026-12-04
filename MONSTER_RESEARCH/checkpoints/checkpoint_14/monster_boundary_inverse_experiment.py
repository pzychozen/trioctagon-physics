"""Checkpoint 08: exact labelled boundary inversion and descent of loop signs.
Python >=3.10, stdlib only. Run beside checkpoint 06/07 JSON files.
"""
from collections import Counter
from itertools import product, permutations, combinations
from functools import reduce
from operator import xor
from pathlib import Path
from hashlib import sha256
import json, random
ROOT=Path(__file__).resolve().parent
CP6=json.loads((ROOT/'monster_selection_results.json').read_text())
CP7=json.loads((ROOT/'monster_gluing_results.json').read_text())
CHECK=Counter(); AX=range(3); V=range(8); HS=(1,-1)
rng=random.Random(314159265)
def require(test,name):
    if not test: raise AssertionError(name)
    CHECK[name]+=1
def wt(x):return x.bit_count()
def par(x):return wt(x)&1
def bits(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b
def mask(seq):return sum(1<<i for i in seq)
def span(basis):
    out={0}
    for v in basis:out|={v^w for w in out}
    return out
def apply(cols,x):return reduce(xor,(cols[i] for i in bits(x)),0)
def echelon(rows):
    b={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in b:x^=b[p]
            else:b[p]=x;break
    return b
def rank(rows):return len(echelon(rows))
def reduced(rows):
    b=echelon(rows)
    for p in sorted(b):
        for q in b:
            if q>p and (b[q]>>p)&1:b[q]^=b[p]
    return tuple(sorted(b.values()))
def signature(b,n):return sha256(b''.join(x.to_bytes((n+7)//8,'little') for x in reduced(b))).hexdigest()
def pack(a,b,c):return a|(b<<8)|(c<<16)
def psign(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(AX,2))
C=span([mask(v for v in V if wt(v^u)<=1) for u in V]);paths={h:set() for h in HS}
for u,p in product(V,permutations(AX)):
    a=u^(1<<p[0]);b=a^(1<<p[1]);paths[psign(p)*(-1)**par(u)].add(mask((u,a,b,u^7)))
D={h:span(paths[h]) for h in HS}
G={h:{pack(a^c,b^c,a^b^c) for a,b,c in product(C,C,D[h])} for h in HS}
GB={h:tuple(echelon(sorted(G[h])).values()) for h in HS}
for h in HS:
    require(len(G[h])==4096 and len(GB[h])==12,'retained_Golay_size')
    digest=sha256(b''.join(w.to_bytes(3,'little') for w in sorted(G[h]))).hexdigest()
    require(digest==CP7['retained_golay_hashes'][str(h)],'retained_Golay_hash')
    require(all(wt(w)%4==0 for w in G[h]),'retained_doubly_even')
    require(all(not par(w&v) for w,v in product(GB[h],repeat=2)),'retained_self_dual')
require(len(G[1]&G[-1])==1024,'retained_intersection')
F={(j,b):tuple(8*j+v for v in V if (v>>j)&1==b) for j,b in product(AX,range(2))}
def gather(w,idx):return mask(k for k,i in enumerate(idx) if (w>>i)&1)
def face(w,j,b):return gather(w,F[j,b])
def incoming(w):return sum(face(w,j,0)<<(4*j) for j in AX)
def coeff(f):
    a,b,c,d=[(f>>i)&1 for i in range(4)]
    return a|((a^b)<<1)|((a^c)<<2)|((a^b^c^d)<<3)
def fromcoeff(t):
    c,u,v,p=[(t>>i)&1 for i in range(4)]
    return c|((c^u)<<1)|((c^v)<<2)|((c^u^v^p)<<3)
def slopes(f):return (coeff(f)>>1)&3
def slope_tuple(w,b):return sum(slopes(face(w,j,b))<<(2*j) for j in AX)
def even_ports(w,b):return all(not par(face(w,j,b)) for j in AX)
# Exhaustive local derivation. A full input has two completions; their
# outgoing slopes are equal. Modulo constants the affine transfer is unique.
local={};T={};Tcols={};blocks={};sections={};OUTMASK=mask(i for j in AX for i in F[j,1])
for h in HS:
    fibres={}
    for w in G[h]:fibres.setdefault(incoming(w),[]).append(w)
    require(set(fibres)=={t for t in range(4096) if not par(t)},'incoming_domain_is_even')
    require(all(len(v)==2 for v in fibres.values()),'incoming_fibre_two')
    sect=sections[h]={t:min(v) for t,v in fibres.items()};sb=[sect[(1<<i)|(1<<11)] for i in range(11)]
    for t,v in fibres.items():
        require(v[0]^v[1]==OUTMASK,'outgoing_constant_ambiguity')
        require(all(par(face(v[0],j,0))==par(face(v[0],j,1)) for j in AX),'opposite_port_parity_conserved')
        require(sect[t]==apply(sb,t&2047),'linear_full_section')
    M={}
    for w in G[h]:
        if not even_ports(w,0):continue
        i,o=slope_tuple(w,0),slope_tuple(w,1)
        require(even_ports(w,1),'affine_ports_stay_affine')
        require(M.setdefault(i,o)==o,'affine_transfer_independent_of_constants')
    require(set(M)==set(range(64)) and len(set(M.values()))==64,'affine_transfer_bijective')
    T[h]=M;Tcols[h]=[M[1<<i] for i in range(6)]
    require(all(M[x]==apply(Tcols[h],x) for x in range(64)),'affine_transfer_linear')
    blocks[h]=[[tuple((Tcols[h][2*i+k]>>(2*j))&3 for k in range(2)) for i in AX] for j in AX]
    for r in blocks[h]:
        for B in r:require(rank(B)==2,'each_local_block_invertible')
    def omega(x,y):return sum(((x>>(2*j))&1)*((y>>(2*j+1))&1)+((x>>(2*j+1))&1)*((y>>(2*j))&1) for j in AX)&1
    require(all(omega(x,y)==omega(M[x],M[y]) for x,y in product(range(64),repeat=2)),'local_transfer_symplectic')
    local[h]={'columns':Tcols[h],'blocks':blocks[h],'legal_incoming_words':len(fibres),'affine_inputs':len(M)}
for j,i in product(AX,repeat=2):
    require(rank([a^b for a,b in zip(blocks[1][j][i],blocks[-1][j][i])])==2,'each_sign_difference_block_invertible')
require(rank([a^b for a,b in zip(Tcols[1],Tcols[-1])])==2,'whole_local_transfer_difference_rank2')
# An independently identified common frame for the two transfer matrices.
# E embeds the two-dimensional image of T_+-I into three port planes.
E=[30,43];Eb=[tuple((v>>(2*j))&3 for v in E) for j in AX]
require(set(span(E))=={apply(Tcols[1],x)^x for x in range(64)},'collective_moving_plane')
require(all(rank(e)==2 for e in Eb),'moving_plane_each_port_isomorphism')
Ei=[[next(k for k in range(4) if apply(e,k)==v) for v in range(4)] for e in Eb]
def normalize(s):return sum(Ei[j][(s>>(2*j))&3]<<(2*j) for j in AX)
def denormalize(s):return sum(apply(Eb[j],(s>>(2*j))&3)<<(2*j) for j in AX)
# GF(4) encoding 0, 1, omega, omega^2 = 0,1,2,3.
def fmul(a,b):
    v=(a if b&1 else 0)^((a<<1) if b&2 else 0)
    return v^7 if v&4 else v

def fconj(a):return fmul(a,a)
def fvec(s):return [(s>>(2*j))&3 for j in AX]
def fpack(v):return sum(x<<(2*j) for j,x in enumerate(v))
def herm(a,b):return reduce(xor,(fmul(x,fconj(y)) for x,y in zip(a,b)),0)
hexacode={}
for h in HS:
    scalar=2 if h==1 else 3;off=scalar^1
    tab={s:normalize(T[h][denormalize(s)]) for s in range(64)}
    for s in range(64):
        v=fvec(s);balance=reduce(xor,v,0)
        predicted=fpack([x^fmul(off,balance) for x in v])
        require(tab[s]==predicted,'native_projector_F4_transfer')
        require(T[-h][T[h][s]]==s and T[h][T[h][T[h][s]]]==s,'orientation_inverse_order_three')
    require(sum(tab[s]==s for s in range(64))==16,'transfer_fixed_dimension_four')
    code=[fvec(s)+fvec(tab[s]) for s in range(64)]
    wd=Counter(sum(v!=0 for v in w) for w in code)
    require(wd=={0:1,4:45,6:18},'hexacode_weight_distribution')
    require(all(herm(a,b)==0 for a,b in product(code,repeat=2)),'hexacode_hermitian_self_dual')
    M=[[scalar if i==j else off for i in AX] for j in AX]
    # Scale input and output coordinates to the conventional systematic form.
    inv=lambda v:fconj(v)
    cols=[inv(v) for v in M[0]];rows=[inv(fmul(M[j][0],cols[0])) for j in AX]
    std=[[fmul(rows[j],fmul(M[j][i],cols[i])) for i in AX] for j in AX]
    expect=[[1,1,1],[1,scalar,off],[1,off,scalar]]
    require(std==expect,'hexacode_standard_form')
    hexacode[h]={'normalized_matrix':M,'standard_matrix':std,'weight_distribution':dict(wd),'input_column_scales':cols,'output_row_scales':rows}
# Within the class of F4-linear maps that fix the transverse plane pointwise,
# unitarity permits precisely three scalar actions on the balanced line.
unitary_candidates=[]
for a in range(4):
    for b in range(4):
        M=[[a if i==j else b for i in AX] for j in AX]
        if a^b==1 and all(herm(M[i],M[j])==int(i==j) for i,j in product(AX,repeat=2)):
            unitary_candidates.append((a,b))
require(set(unitary_candidates)=={(1,0),(2,3),(3,2)},'normalized_unitary_selection')

# Directed sweep for slope data. No physical time law is assumed.
def cells_of(shape):return list(product(*(range(n) for n in shape)))
def shift(c,j,d):return tuple(v+(d if i==j else 0) for i,v in enumerate(c))
def ports(shape,side):return [(c,j,side) for c in cells_of(shape) for j in AX if c[j]==(shape[j]-1 if side else 0)]
def transfer(shape,h,initial):
    o={}
    for c in cells_of(shape):
        v=sum((o[shift(c,j,-1),j,1] if c[j]>0 else initial.get((c,j,0),0))<<(2*j) for j in AX)
        w=T[h[c]][v]
        for j in AX:o[c,j,1]=(w>>(2*j))&3
    return {p:o[p] for p in ports(shape,1)}
def probes(shape,h,i=0,j=1):
    k=3-i-j;obs={}
    for p in ports(shape,0):
        c,a,b=p
        if a!=i:continue
        out=transfer(shape,h,{p:1})
        for q,v in out.items():
            d,e,f=q
            if e==j and d[k]==c[k]:obs[d[i],c[j],c[k]]=v
    return obs
def cellcoord(i,j,x,y,z):
    a=[0]*3;a[i]=x;a[j]=y;a[3-i-j]=z;return tuple(a)
def rectangle_probe(shape,known,i,j,x,y,z,candidate):
    target=cellcoord(i,j,x,y,z);out={}
    for u in range(x+1):
        for v in range(y,shape[j]):
            c=cellcoord(i,j,u,v,z);h=candidate if c==target else known[c]
            a=out[u-1,v,i] if u else int(v==y);b=out[u,v-1,j] if v>y else 0
            r=T[h][(a<<(2*i))|(b<<(2*j))]
            out[u,v,i]=(r>>(2*i))&3;out[u,v,j]=(r>>(2*j))&3
    return out[x,shape[j]-1,j]
def decode(shape,obs,i=0,j=1):
    k=3-i-j;found={}
    for z in range(shape[k]):
        for x in range(shape[i]):
            for y in reversed(range(shape[j])):
                c=cellcoord(i,j,x,y,z)
                a,b=(rectangle_probe(shape,found,i,j,x,y,z,h) for h in HS)
                require(a!=b,'inverse_candidate_predictions_distinct')
                if obs[x,y,z]==a:found[c]=1
                elif obs[x,y,z]==b:found[c]=-1
                else:raise ValueError('inconsistent probe data')
    return found
# Independent full port-word sweep and global basis, no use of slope matrices.
def full_sweep(shape,h,initial,flips=0):
    wfield=0;out={}
    for n,c in enumerate(cells_of(shape)):
        v=sum((out[shift(c,j,-1),j,1] if c[j]>0 else initial.get((c,j,0),0))<<(4*j) for j in AX)
        if v not in sections[h[c]]:raise ValueError('illegal incoming parity')
        w=sections[h[c]][v]^(OUTMASK if (flips>>n)&1 else 0)
        wfield|=w<<(24*n)
        for j in AX:out[c,j,1]=face(w,j,1)
    return wfield,{p:out[p] for p in ports(shape,1)}
def exterior_indices(shape):
    out=[]
    for n,c in enumerate(cells_of(shape)):
        for j,b in product(AX,range(2)):
            if c[j]==(shape[j]-1 if b else 0):out.extend(24*n+i for i in F[j,b])
    return out
def ext(w,shape):return gather(w,exterior_indices(shape))
def parity_potential(shape,pair):
    k,u=pair
    return {p:fromcoeff(8*int(i!=k and c[k]==u)) for p in ports(shape,0) for c,i,b in [p]}
def global_generators(shape,h):
    for p in ports(shape,0):
        for t in (1,2,4):yield full_sweep(shape,h,{p:fromcoeff(t)})[0]
    for p in [(j,u) for j in AX for u in range(shape[j])][:-1]:yield full_sweep(shape,h,parity_potential(shape,p))[0]
    for n in range(len(cells_of(shape))):yield full_sweep(shape,h,{},1<<n)[0]
def paired_basis(shape,h):
    gen=list(global_generators(shape,h));n=len(cells_of(shape));a,b,c=shape;S=a*b+a*c+b*c
    require(len(gen)==rank(gen)==n+3*S+a+b+c-1,'direct_sweep_global_dimension')
    ix=exterior_indices(shape);piv={};ker=[]
    for w in gen:
        p=gather(w,ix);z=w
        while p:
            i=p.bit_length()-1
            if i in piv:p^=piv[i][0];z^=piv[i][1]
            else:piv[i]=(p,z);break
        if not p:ker.append(z)
    B,L=zip(*[piv[i] for i in sorted(piv)])
    require(len(B)==4*S and len(ker)==(a-1)*(b-1)*(c-1),'direct_sweep_boundary_and_kernel_dimensions')
    require(all(gather(w,ix)==b for b,w in zip(B,L)),'boundary_lifts')
    require(all(not gather(w,ix) for w in ker),'zero_boundary_lifts')
    return B,L,ker,gen
# Exhaustive eight-cell sign census, independent reconstruction of old hashes.
shape=(2,2,2);cs=cells_of(shape);old={tuple(x['tau']):x['sha256'] for x in CP7['exhaustive_2x2x2']['boundary_hashes']}
census={};affine_signature={}
for tau in product(HS,repeat=8):
    h={c:s*(-1)**(sum(c)%2) for c,s in zip(cs,tau)};ob=probes(shape,h)
    require(decode(shape,ob)==h,'exhaustive_eight_cell_inverse')
    B,L,ker,gen=paired_basis(shape,h);sig=signature(B,96)
    require(sig==old[tau],'checkpoint07_independent_boundary_hash')
    census[tau]=reduced(B);affine_signature[tau]=tuple(ob[p] for p in sorted(ob))
require(len(set(affine_signature.values()))==256,'eight_cell_probe_signature_injective')
dist={k:Counter() for k in range(1,9)}
for p,q in combinations(census,2):
    k=sum(x!=y for x,y in zip(p,q));d=rank(census[p]+census[q])-48
    require(2<=d<=2*k,'pair_distance_bounds');dist[k][d]+=1
# Larger tests, every ordered distinct input/output axis pair on small boxes.
large=[]
for shape in [(1,1,1),(1,5,3),(2,3,4),(3,3,3),(4,4,4),(6,6,6),(8,8,8),(12,12,12)]:
    cs=cells_of(shape);patterns=[('all_plus',dict.fromkeys(cs,1)),('checkerboard',{x:(-1)**sum(x) for x in cs}),('random',{x:rng.choice(HS) for x in cs})]
    if len(cs)>=512:patterns=patterns[-1:]
    for name,h in patterns:
        for i,j in (list(permutations(AX,2)) if len(cs)<=64 else [(0,1)]):
            ob=probes(shape,h,i,j);require(decode(shape,ob,i,j)==h,'larger_inverse')
            starts=[p for p in ports(shape,0) if p[1]==i]
            if len(starts)>16:starts=rng.sample(starts,8)
            for p in starts:
                wf,o=full_sweep(shape,h,{p:fromcoeff(2)},rng.getrandbits(len(cs)));c0=p[0];k=3-i-j
                require(all(slopes(o[q])==ob[q[0][i],c0[j],c0[k]] for q in o if q[1]==j and q[0][k]==c0[k]),'independent_full_word_probe_agreement')
            large.append({'shape':list(shape),'pattern':name,'input_axis':i,'output_axis':j,'cells':len(cs),'probes':shape[j]*shape[3-i-j],'all_signs_recovered':True})
# Normalized slope transfer on entire boundary is GF(4)-linear and unitary.
# Verify exact matrices for several shapes; independent full-word tests above
# already show the quotient response is the true normal-port boundary data.
network_hex=[]
for shape in [(1,1,1),(2,1,1),(2,2,2),(2,3,4),(4,4,4),(6,6,6),(8,8,8)]:
    cs=cells_of(shape);h={c:rng.choice(HS) for c in cs};ins=ports(shape,0);outs=ports(shape,1);cols=[]
    for p in ins:
        a=p[1];o=transfer(shape,h,{p:apply(Eb[a],1)})
        col=[Ei[q[1]][o[q]] for q in outs];cols.append(col)
        # Check field-linearity on each input generator, not only at scalar 1.
        for scalar in (2,3):
            o=transfer(shape,h,{p:apply(Eb[a],scalar)})
            require([Ei[q[1]][o[q]] for q in outs]==[fmul(scalar,v) for v in col],'global_GF4_linearity_on_port_basis')
    require(all(herm(u,v)==int(i==j) for i,u in enumerate(cols) for j,v in enumerate(cols)),'global_Hermitian_unitary')
    cw=[sum(v!=0 for v in col) for col in cols]
    require(min(cw)>=3 and all(w%2==1 for w in cw),'global_no_weight_two_graph_word')
    # Exact enumeration of the whole GF(4) graph code when small enough.
    rec={'shape':list(shape),'field_length':2*len(ins),'field_dimension':len(ins),'single_input_output_weight_min':min(cw),'single_input_output_weight_max':max(cw)}
    if len(ins)<=6:
        wd=Counter()
        for a in product(range(4),repeat=len(ins)):
            out=[reduce(xor,(fmul(t,col[j]) for t,col in zip(a,cols)),0) for j in range(len(outs))]
            wd[sum(v!=0 for v in a)+sum(v!=0 for v in out)]+=1
        require(min(w for w in wd if w)>=4,'small_GF4_graph_min_distance')
        rec['enumerated_weight_distribution']=dict(wd)
    network_hex.append(rec)

# Loop phase descent. Internal words are concatenated (24 bits per cell).
def qphase(w):
    require(wt(w)%4==0,'phase_integral');return (wt(w)//4)&1
def bphase(w,v):
    require(wt(w&v)%2==0,'commutator_integral');return (wt(w&v)//2)&1
def compact_block(shape,c):
    ix={u:i for i,u in enumerate(cells_of(shape))};w=0
    for v in V:
        u=tuple(c[j]+((v>>j)&1) for j in AX)
        m=mask(i for j in AX for i in F[j,1-((v>>j)&1)])
        w|=m<<(24*ix[u])
    return w
def cubic_factor(L):
    Q=mask(i for i,w in enumerate(L) if qphase(w));P=[];A=[];terms={}
    def term(l,r):terms[l]=terms.get(l,0)^(1<<r)
    for i in bits(Q):term(1<<i,i)
    for i,j in combinations(range(len(L)),2):
        if bphase(L[i],L[j]):P.append((i,j));term(1<<i,j)
    for i,j,k in combinations(range(len(L)),3):
        if par(L[i]&L[j]&L[k]):
            A.append((i,j,k));term((1<<i)|(1<<j),k);term((1<<i)|(1<<k),j);term((1<<j)|(1<<k),i)
    def theta(x,y):return par(y&reduce(xor,(v for l,v in terms.items() if x&l==l),0))
    return theta,{'linear_terms':wt(Q),'quadratic_terms':len(P),'cubic_terms':len(A)}
loop_records=[];witnesses={}
for shape in [(1,1,1),(2,1,1),(2,2,1),(2,2,2),(2,3,4),(3,3,3),(4,4,4)]:
    cs=cells_of(shape);a,b,c=shape
    for name,h in [('plus',dict.fromkeys(cs,1)),('random',{x:rng.choice(HS) for x in cs})]:
        B,L,ker,gen=paired_basis(shape,h)
        require(all(wt(w)%4==0 for w in gen) and all(not par(w&v) for w,v in product(gen,repeat=2)),'matched_space_doubly_even_self_orthogonal')
        compact=[compact_block(shape,c) for c in cells_of(tuple(t-1 for t in shape))]
        require(len(compact)==rank(compact)==len(ker),'compact_basis_size')
        require(rank(compact+ker)==len(ker),'compact_kernel_same_span')
        for k in compact:
            require(qphase(k)==0,'compact_square_trivial')
            require(all(bphase(k,x)==0 for x in gen),'compact_commutator_trivial')
            if len(gen)<=120:require(all(not par(k&x&y) for x,y in product(gen,repeat=2)),'compact_associator_trivial')
        for _ in range(100):
            u,v,t=[rng.getrandbits(len(L)) for j in AX];k=apply(ker,rng.getrandbits(len(ker)));x,y,z=(apply(L,i) for i in (u,v,t))
            require(qphase(x^k)==qphase(x),'lift_independent_square');require(bphase(x^k,y)==bphase(x,y),'lift_independent_commutator')
            require(par(x&y&z)==par(apply(B,u)&apply(B,v)&apply(B,t)),'associator_boundary_only')
        require(all(not par(w&v) for w,v in product(B,repeat=2)),'boundary_self_dual')
        a,b,c=shape
        typeII=all(wt(b)%4==0 for b in B)
        require(typeII==(a%2==b%2==c%2),'boundary_TypeII_parity_criterion')
        for b,x in zip(B,L):
            if wt(b)%4:witnesses.setdefault('singly_even_boundary',{'shape':list(shape),'boundary_hex':hex(b),'interior_lift_hex':hex(x),'boundary_weight':wt(b),'interior_weight':wt(x)})
            elif typeII and qphase(x)!=((wt(b)//4)&1):witnesses.setdefault('TypeII_weight_not_inherited_phase',{'shape':list(shape),'boundary_hex':hex(b),'interior_lift_hex':hex(x),'boundary_weight':wt(b),'interior_weight':wt(x),'inherited_q':(wt(x)//4)&1,'naive_q':(wt(b)//4)&1})
        rec={'shape':list(shape),'pattern':name,'boundary_dimension':len(B),'compact_dimension':len(ker),'boundary_doubly_even':typeII}
        if len(B)<=48:
            theta,terms=cubic_factor(L);rec['factor_terms']=terms
            def mult(u,v):return (u[0]^v[0],u[1]^v[1]^theta(u[0],v[0]))
            for _ in range(400):
                x,y,z=[rng.getrandbits(len(B)) for i in AX];X,Y,Z=[apply(L,t) for t in (x,y,z)]
                require(theta(x,x)==qphase(X),'boundary_factor_square');require(theta(x,y)^theta(y,x)==bphase(X,Y),'boundary_factor_commutator')
                require(theta(x,y)^theta(x^y,z)^theta(y,z)^theta(x,y^z)==par(X&Y&Z),'boundary_factor_associator')
                u,v,w=(x,0),(y,0),(z,0);require(mult(mult(u,v),mult(w,u))==mult(u,mult(mult(v,w),u)),'boundary_factor_Moufang')
            rec['Moufang_samples']=400
            hit=next(((i,j,k) for i,j,k in combinations(range(len(L)),3) if par(L[i]&L[j]&L[k])),None)
            if hit:witnesses.setdefault('nonassociative_boundary_'+str(len(B)),{'shape':list(shape),'basis_indices':list(hit),'boundary_hex':[hex(B[i]) for i in hit],'triple_intersection_parity':1})
        loop_records.append(rec)
# Global spatial transformations transport sign fields and preserve multiplication
# invariants. A pure channel cycle, unlike a simultaneous spatial cycle, fails.
def perm_vertex(v,p,m):return mask(p[i] for i in AX if (v>>i)&1)^m
def perm_word(w,p,m):return mask(8*p[i]+perm_vertex(v,p,m) for i,v in product(AX,V) if (w>>(8*i+v))&1)
for p,m in product(permutations(AX),V):
    det=psign(p)*(-1)**par(m)
    for h in HS:require({perm_word(w,p,m) for w in G[h]}==G[h*det],'signed_cube_action_on_local_code')
shape=(2,2,2);cs=cells_of(shape);h={c:rng.choice(HS) for c in cs};index={c:i for i,c in enumerate(cs)};B,L,ker,gen=paired_basis(shape,h)
def perm_cell(c,p,m):
    d=[0]*3
    for i in AX:d[p[i]]=1-c[i] if (m>>p[i])&1 else c[i]
    return tuple(d)
def fieldperm(w,p,m):
    out=0
    for n,c in enumerate(cs):out|=perm_word((w>>(24*n))&0xffffff,p,m)<<(24*index[perm_cell(c,p,m)])
    return out
for p,m in product(permutations(AX),V):
    det=psign(p)*(-1)**par(m);target={perm_cell(c,p,m):det*s for c,s in h.items()}
    BB,LL,kk,gg=paired_basis(shape,target);mapped=[fieldperm(w,p,m) for w in gen]
    require(rank(mapped+gg)==len(gg),'global_cube_covariance_full_span')
    require(reduced([ext(w,shape) for w in mapped])==reduced(BB),'global_cube_covariance_boundary_span')
    require(all(wt(w)==wt(v) for w,v in zip(gen,mapped)),'global_cube_covariance_phase_preserved')
shape=(2,1,1);cs=cells_of(shape);h=dict.fromkeys(cs,1);B,L,ker,gen=paired_basis(shape,h)
def cycle_only(w):return (w>>16)|((w&65535)<<8)
for w in gen:
    a,b=(w&0xffffff,w>>24);ca,cb=cycle_only(a),cycle_only(b)
    if face(ca,0,1)!=face(cb,0,0):
        require(face(a,0,1)==face(b,0,0) and ca in G[1] and cb in G[1],'channel_cycle_only_breaks_matching')
        witnesses['channel_only_rotation_failure']={'shape':[2,1,1],'original_words':[hex(a),hex(b)],'rotated_words':[hex(ca),hex(cb)],'original_shared_face':face(a,0,1),'rotated_faces':[face(ca,0,1),face(cb,0,0)]};break
else:raise AssertionError('channel-only counterexample absent')
out={'scope':'Fixed-label open rectangular normal-port matching of checkpoint 07. Static algebra, not physical dynamics or Monster necessity.','input_hashes':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in ['monster_selection_results.json','monster_gluing_results.json']},'local_transfer':local,'hexacode':{'moving_plane_basis':E,'port_frame_columns':Eb,'by_sign':hexacode,'unitary_candidates_diagonal_offdiagonal':unitary_candidates},'exhaustive_eight_cell':{'assignments':256,'distinct_probe_signatures':len(set(affine_signature.values())),'all_prior_boundary_hashes_match':True,'pairwise_intersection_codimension_by_Hamming_distance':{str(k):dict(sorted(v.items())) for k,v in dist.items()}},'larger_inversions':large,'network_GF4_codes':network_hex,'boundary_loop_tests':loop_records,'witnesses':witnesses,'checks':dict(sorted(CHECK.items()))}
print(json.dumps(out,indent=2,sort_keys=True))
