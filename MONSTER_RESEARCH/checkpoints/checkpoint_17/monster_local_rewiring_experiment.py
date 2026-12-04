"""CP13: boundary-exact reversible rewiring and the commutator of local lifts.
Pure Python 3.10+. Run beside CP07/08/12 JSON. No repository writes.
"""
from pathlib import Path
from itertools import product, permutations, combinations
from collections import Counter
from functools import reduce
from operator import xor
from hashlib import sha256
import json, random
ROOT=Path(__file__).resolve().parent
CP7=json.loads((ROOT/'monster_gluing_results.json').read_text())
CP8=json.loads((ROOT/'monster_boundary_inverse_results.json').read_text())
CP12=json.loads((ROOT/'monster_reconnection_results.json').read_text())
AX=range(3);V=range(8);H=(1,-1);D=range(4);CHECK=Counter();rng=random.Random(314159265)
def req(v,name,n=1):
    if not v:raise AssertionError(name)
    CHECK[name]+=n
def X(v):return reduce(xor,v,0)
def bits(v):
    while v:
        w=v&-v;yield w.bit_length()-1;v^=w
def mask(v):return sum(1<<i for i in v)
def par(v):return v.bit_count()&1
def ap(cs,v):return X(cs[i] for i in bits(v))
def span(gs):
    r={0}
    for g in gs:r|={g^x for x in r}
    return r
def ech(rows):
    b={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in b:x^=b[p]
            else:b[p]=x;break
    return b
def rank(rows):return len(ech(rows))
def canon(rows):
    b=ech(rows)
    for p in sorted(b):
        for q in b:
            if q>p and b[q]>>p&1:b[q]^=b[p]
    return tuple(sorted(b.values()))
def nullspace(rows,n):
    b=ech(rows)
    for p in sorted(b):
        for q in b:
            if q>p and b[q]>>p&1:b[q]^=b[p]
    return [(1<<i)|mask(p for p,x in b.items() if x>>i&1) for i in range(n) if i not in b]
def fmul(a,b):
    v=(a if b&1 else 0)^((a<<1) if b&2 else 0)
    return v^7 if v&4 else v
def omega(h):return 2 if h==1 else 3
def pack(v):return sum(x<<(2*j) for j,x in enumerate(v))
def sgn(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(AX,2))
def word(a,b,c):return a|(b<<8)|(c<<16)
# Independently rebuild the local code from the star and chiral path masks.
C=span(mask(v for v in V if (v^u).bit_count()<=1) for u in V)
PATH={h:span(mask((u,u^(1<<p[0]),u^(1<<p[0])^(1<<p[1]),u^7)) for u,p in product(V,permutations(AX)) if sgn(p)*(-1)**par(u)==h) for h in H}
G={h:{word(a^c,b^c,a^b^c) for a,b,c in product(C,C,PATH[h])} for h in H}
F={(j,b):tuple(8*j+v for v in V if (v>>j)&1==b) for b,j in product(range(2),AX)}
PORTS=tuple(F);E=CP8['hexacode']['moving_plane_basis'];req(E==[30,43],'retained_normal_frame')
Eb=[tuple((v>>(2*j))&3 for v in E) for j in AX]
DEN=[[ap(e,s) for s in D] for e in Eb];NORM=[[e.index(s) for s in D] for e in DEN]
def face(w,j,b):return sum(((w>>v)&1)<<k for k,v in enumerate(F[j,b]))
def slope(f):return ((f&1)^((f>>1)&1))|(((f&1)^((f>>2)&1))<<1)
def port(c,s,p):
    r=s&1;t=s>>1
    return c|((c^r)<<1)|((c^t)<<2)|((c^r^t^p)<<3)
def inraw(w,b):return pack(slope(face(w,j,b)) for j in AX)
def pm(w,p):return mask(p[i] for i in bits(w))
NEW={};GB={};L={};TABLE={};SRC={};INV={};MATCH={}
for h in H:
    req(sha256(b''.join(w.to_bytes(3,'little') for w in sorted(G[h]))).hexdigest()==CP7['retained_golay_hashes'][str(h)],'retained_Golay_hash')
    for d in D:
        perm=list(range(24))
        for j in AX:
            i=8*j+(d^(1<<j));k=8*j+(d^(1<<j)^7);perm[i],perm[k]=perm[k],perm[i]
        code=NEW[h,d]={pm(w,perm) for w in G[h]};GB[h,d]=tuple(ech(sorted(code)).values())
        tab={};fibre=Counter()
        for w in code:
            req(w.bit_count()%4==0 and len({par(face(w,j,b)) for j,b in PORTS})==1,'local_words_doubly_even_common_parity')
            p=par(face(w,0,0));x=inraw(w,0);y=inraw(w,1);k=X(face(w,j,b)&1 for j,b in PORTS)
            req(tab.setdefault((p,x),(y,k))==(y,k),'local_transfer_well_defined')
            fibre[sum(face(w,j,0)<<(4*j) for j in AX)]+=1
        req(len(fibre)==1024 and set(fibre.values())=={4} and len(tab)==128,'four_completions')
        cols=[tab[0,1<<i][0] for i in range(6)];off,k=tab[1,0];ell=mask(i for i in range(6) if tab[0,1<<i][1])
        rec=next(x for x in CP12['new_local_transfers'] if (x['h'],x['d'])==(h,d))
        req((cols,off,ell,k)==(rec['even_slope_columns'],rec['odd_slope_offset'],rec['constant_sum_mask'],rec['odd_constant_offset']),'retained_local_transfer')
        L[h,d]=(cols,off,ell,k);TABLE[h,d]=tab
        for (p,x),(y,kc) in tab.items():
            req((y,kc)==(ap(cols,x)^(p*off),par(ell&x)^(p*k)),'local_affine_formula')
            if p:
                req(kc==1^X(int((v>>(2*j))&3==3) for v in (x,y) for j in AX),'local_odd_constant_from_weight')
        src=SRC[h,d]=NORM[0][(off^63)&3]
        req(off^63==pack(DEN[j][src] for j in AX),'balanced_source')
        INV[h,src]=d
for h in H:
    req(set(SRC[h,d] for d in D)==set(D),'source_bijection')
    for a,b in product(D,repeat=2):
        aa,bb,cc=INV[h,a],INV[h,b],INV[h,a^b]
        req(L[h,aa][2]^L[h,bb][2]^L[h,INV[h,0]][2]==L[h,cc][2],'constant_mask_affine_in_source')

def cells(shape):return list(product(*(range(n) for n in shape)))
def shift(c,j,t):return tuple(x+(t if i==j else 0) for i,x in enumerate(c))
def boundaries(shape):
    cs=cells(shape)
    return ([(c,j,0) for c in cs for j in AX if c[j]==0],[(c,j,1) for c in cs for j in AX if c[j]==shape[j]-1])
def inedges(shape):return [(c,j) for c in cells(shape) for j in AX if c[j]<shape[j]-1]
def area(shape):return sum(shape[i]*shape[j] for i,j in combinations(AX,2))
def sweep(shape,h,d,p,raw_inputs=0,free=0):
    """Exact linear section, with 3 bits/incoming port and 2 bits/cell."""
    a,_=boundaries(shape);v={}
    for i,k in enumerate(a):
        r=(raw_inputs>>(3*i))&7;v[k]=port(r&1,r>>1,p)
    for i,c in enumerate(cells(shape)):
        for j in AX:
            if c[j]:v[c,j,0]=v[shift(c,j,-1),j,1]
        x=pack(slope(v[c,j,0]) for j in AX);y,k=TABLE[h[c],d[c]][p,x]
        t=(free>>(2*i))&3;c0=t&1;c1=t>>1;c2=c0^c1^k^X(v[c,j,0]&1 for j in AX)
        for j,cc in enumerate((c0,c1,c2)):v[c,j,1]=port(cc,(y>>(2*j))&3,p)
    return v
def slope_sweep(shape,h,d):
    out={};kap=0
    for c in cells(shape):
        x=pack(out[shift(c,j,-1),j] if c[j] else 0 for j in AX);y,k=TABLE[h[c],d[c]][1,x];kap^=k
        for j in AX:out[c,j]=(y>>(2*j))&3
    return sum(out[c,j]<<(2*i) for i,(c,j,b) in enumerate(boundaries(shape)[1])),kap
def kap_formula(shape,b):return (len(cells(shape))&1)^X(int((b>>(2*j))&3==3) for j in range(area(shape)))
def descriptor(shape,h,d):
    b,k=slope_sweep(shape,h,d);req(k==kap_formula(shape,b),'global_odd_constant_from_weight');return b,k
def exterior(shape,v):return tuple(v[k] for k in sum(boundaries(shape),[]))
def validate(shape,h,d,v):
    for c in cells(shape):
        w=0
        for j,b in PORTS:
            f=v[c,j,b];w|=mask(i for k,i in enumerate(F[j,b]) if f>>k&1)
            if b and c[j]<shape[j]-1:req(f==v[shift(c,j,1),j,0],'actual_internal_matching')
        req(w in NEW[h[c],d[c]],'actual_local_word_membership')
    return True
def qglobal(v):
    n=sum(f.bit_count() for f in v.values());req(n%4==0,'global_doubly_even');return (n//4)&1
def qbd(shape,v):
    w=sum((-1 if sum(c)%2==0 else 1)*v[c,j,b].bit_count() for c,j,b in sum(boundaries(shape),[]));req(w%4==0,'signed_boundary_weight_divisible4');return (w//4)&1
# Independent binary nullspace projection in the original 24-bit local codes.
def boundary_basis(shape,h,d):
    cs=cells(shape);ix={c:i for i,c in enumerate(cs)};ev={c:[mask(k for k,g in enumerate(GB[h[c],d[c]]) if g>>i&1)<<(12*ix[c]) for i in range(24)] for c in cs}
    rows=[];ext=[]
    for c in cs:
        for j,b in PORTS:
            v=shift(c,j,2*b-1)
            if v not in ix:ext.extend(ev[c][i] for i in F[j,b])
            elif b:rows.extend(ev[c][i]^ev[v][l] for i,l in zip(F[j,1],F[j,0]))
    ns=nullspace(rows,12*len(cs));bb=canon(mask(i for i,r in enumerate(ext) if par(r&w)) for w in ns)
    req(len(bb)==4*area(shape),'independent_boundary_dim');return bb

OFF=list(product(range(2),repeat=3))
def patch(base):return {tuple(a+b for a,b in zip(base,v)) for v in OFF}
def pedges(base):
    P=patch(base);return {(c,j) for c in P for j in AX if shift(c,j,1) in P}
def tree(base):
    # Deterministic but adopted routing: first nonzero local coordinate.
    result={}
    for c in sorted(patch(base)-{base}):
        j=next(i for i in AX if c[i]!=base[i]);result[c]=(shift(c,j,-1),j)
    return result
def route(base,rs):
    r=set(rs);z=set()
    for c,(a,j) in sorted(tree(base).items(),reverse=True):
        if c in r:r.remove(c);r.symmetric_difference_update([a]);z.add((a,j))
    req(not r,'tree_residual_even');return z
def update_d(h,d,base,t):
    out=d.copy()
    for c in patch(base):
        ds=fmul(omega(h[c]),t) if sum(x-y for x,y in zip(c,base))%2 else t
        out[c]=INV[h[c],SRC[h[c],d[c]]^ds]
    return out
def move(shape,h,d,v,base,t):
    P=patch(base);p=par(v[base,0,0]);nd=update_d(h,d,base,t);nv=v.copy()
    for c,j in pedges(base):
        f=port(0,DEN[j][t] if p else 0,0)
        nv[c,j,1]^=f;nv[shift(c,j,1),j,0]^=f
    rs=set()
    for c in P:
        x=pack(slope(nv[c,j,0]) for j in AX);y,k=TABLE[h[c],nd[c]][p,x]
        req(y==pack(slope(nv[c,j,1]) for j in AX),'local_move_slope_compatibility')
        if k!=X(nv[c,j,b]&1 for j,b in PORTS):rs.add(c)
    for c,j in route(base,rs):nv[c,j,1]^=15;nv[shift(c,j,1),j,0]^=15
    return nd,nv

def testmove(shape,h,d,v,base,t):
    nd,nv=move(shape,h,d,v,base,t);validate(shape,h,nd,nv)
    req(exterior(shape,v)==exterior(shape,nv),'pointwise_boundary_conserved')
    req(all(v[k]==nv[k] for k in v if k[0] not in patch(base)),'outside_cells_unchanged')
    req(qglobal(v)==qglobal(nv)==qbd(shape,v),'square_phase_conserved')
    req(move(shape,h,nd,nv,base,t)==(d,v),'move_exact_inverse')
    req(sum(d[c]!=nd[c] for c in d)==(8 if t else 0),'eight_cells_change')
    return nd,nv

def make(shape,p=None):
    cs=cells(shape);h={c:rng.choice(H) for c in cs};d={c:rng.randrange(4) for c in cs};v=sweep(shape,h,d,rng.randrange(2) if p is None else p,rng.getrandbits(3*area(shape)),rng.getrandbits(2*len(cs)))
    return h,d,v
# Exhaust one 2^3 diagonal-field universe, independently sweeping every field.
shape=(2,2,2);cs=cells(shape);h=dict(zip(cs,CP12['small_boundary_collision']['h']));counts=Counter();extras=Counter()
for v in range(4**8):
    d={c:(v>>(2*i))&3 for i,c in enumerate(cs)};b,k=descriptor(shape,h,d);counts[b]+=1;extras[b,k]+=1
req(len(counts)==len(extras)==4**7 and set(counts.values())==set(extras.values())=={4},'complete_small_fiber_census')
# For all 256 h patterns and all three nonzero moves, direct local state test.
for sign in product(H,repeat=8):
    h=dict(zip(cs,sign));d={c:rng.randrange(4) for c in cs};b=descriptor(shape,h,d)
    for t in (1,2,3):
        nd=update_d(h,d,(0,0,0),t);req(descriptor(shape,h,nd)==b,'all_chirality_patterns_invariant')
        for p in (0,1):
            v=sweep(shape,h,d,p,rng.getrandbits(36),rng.getrandbits(16));testmove(shape,h,d,v,(0,0,0),t)
# Independently project actual code nullspaces on selected finite arrays.
network_results=[]
for shape in ((1,1,1),(1,2,3),(2,2,2),(2,3,4),(3,3,3),(4,4,4),(6,6,6),(8,8,8)):
    cs=cells(shape);n=len(cs);s=area(shape);K=(shape[0]-1)*(shape[1]-1)*(shape[2]-1);h,d,v=make(shape)
    zero=dict.fromkeys(cs,0);b0,_=descriptor(shape,h,zero);cols=[]
    for c in cs:
        for bit in (1,2):
            dd=zero.copy();dd[c]=INV[h[c],bit];cols.append(descriptor(shape,h,dd)[0]^b0)
    brank=rank(cols);moves=[];bs=list(product(*(range(n-1) for n in shape)))
    for base in bs:
        for t in (1,2):
            nd=update_d(h,zero,base,t);w=sum(SRC[h[c],nd[c]]<<(2*i) for i,c in enumerate(cs));moves.append(w)
            req(ap(cols,w)==0,'elementary_moves_in_source_kernel')
    req(brank==2*(n-K) and rank(moves)==2*K,'elementary_moves_span_entire_kernel')
    if n<=64:
        old=boundary_basis(shape,h,d);d2=d.copy()
        for base in bs:d2=update_d(h,d2,base,rng.randrange(4))
        req(boundary_basis(shape,h,d2)==old,'full_boundary_code_independent_projection')
        for base in bs[:8]:
            d,v=testmove(shape,h,d,v,base,rng.randrange(1,4))
    network_results.append({'shape':shape,'cells':n,'boundary_dim':4*s,'source_rank':brank,'invisible_dimension':2*K,'elementary_move_rank':rank(moves),'log2_diagonal_fields_per_boundary':2*K,'log2_boundary_codes_fixed_h':2*(n-K)})
# Same-block additive group, and linearity of the lifts for fixed d transition.
shape=(2,2,2);cs=cells(shape);base=(0,0,0);h,d,v=make(shape);n=1+3*area(shape)+2*len(cs)
def fromparam(x):return sweep(shape,h,d,x&1,(x>>1)&((1<<(3*area(shape)))-1),x>>(1+3*area(shape)))
for a,b in product(D,repeat=2):
    for p in (0,1):
        v=sweep(shape,h,d,p,rng.getrandbits(36),rng.getrandbits(16));da,va=move(shape,h,d,v,base,a)
        req(move(shape,h,da,va,base,b)==move(shape,h,d,v,base,a^b),'same_block_additive_group')
for t in (1,2,3):
    basis=[move(shape,h,d,fromparam(1<<i),base,t)[1] for i in range(n)]
    for _ in range(64):
        x=rng.getrandbits(n);_,v=move(shape,h,d,fromparam(x),base,t)
        req(v=={k:X(basis[i][k] for i in bits(x)) for k in v},'actual_lift_linear_on_state')
# Independently verify the descended q,b,a for random binary combinations.
def form(v,w=None,u=None):
    if w is None:return qglobal(v)
    if u is None:return (sum((x&w[k]).bit_count() for k,x in v.items())//2)&1
    return sum((x&w[k]&u[k]).bit_count() for k,x in v.items())&1
for t in (1,2,3):
    for _ in range(64):
        vs=[fromparam(rng.getrandbits(n)) for j in AX];ws=[move(shape,h,d,v,base,t)[1] for v in vs]
        for k in (1,2,3):req(form(*vs[:k])==form(*ws[:k]),'polarized_forms_conserved')
# Two overlapping lifts: compare actual words and independently predicted cycle.
# Use positive box coordinates for all translated patches.
shape=(4,4,4);base=(1,1,1);cyclehist=Counter();witness=None
for offset in product((-1,0,1),repeat=3):
    B=tuple(a+b for a,b in zip(base,offset));shared=patch(base)&patch(B);k=3-sum(x!=0 for x in offset)
    for t,u in product((1,2,3),repeat=2):
        for p in (0,1):
            h,d,v=make(shape,p);da,va=move(shape,h,d,v,base,t);db,vb=move(shape,h,d,v,B,u)
            dab,vab=move(shape,h,da,va,B,u);dba,vba=move(shape,h,db,vb,base,t)
            req(dab==dba,'diagonal_updates_commute')
            pred=(route(base,shared)^route(B,shared)) if p and t!=u and k%2 else set()
            z=set()
            for c,j in inedges(shape):
                a=vab[c,j,1]^vba[c,j,1];req(a in (0,15),'commutator_constant_only')
                if a:z.add((c,j))
            req(z==pred,'exact_overlap_commutator_formula')
            req(exterior(shape,vab)==exterior(shape,vba)==exterior(shape,v),'commutator_boundary_conservation')
            req(qglobal(vab)==qglobal(vba)==qbd(shape,v),'commutator_phase_conservation')
            cyclehist[len(z)]+=1
            if witness is None and z:
                validate(shape,h,dab,vab);validate(shape,h,dba,vba)
                witness={'shape':shape,'base_a':base,'base_b':B,'t':t,'u':u,'parity':p,'h':[h[c] for c in cells(shape)],'d':[d[c] for c in cells(shape)],'ports':[v[c,j,b] for c in cells(shape) for j,b in PORTS],'cycle_edges':sorted(z)}
# Rank of commutator cycles, only for the chosen tree (not intrinsic).
cycle_ranks=[]
for m in (2,3,4,5,6,8):
    shape=(m,)*3;ed=inedges(shape);ix={e:i for i,e in enumerate(ed)};bs=list(product(range(m-1),repeat=3));S=set(bs);rows=[]
    for a in bs:
        for o in product((-1,0,1),repeat=3):
            if sum(x!=0 for x in o)!=2:continue
            b=tuple(x+y for x,y in zip(a,o))
            if b<=a or b not in S:continue
            z=route(a,patch(a)&patch(b))^route(b,patch(a)&patch(b));rows.append(mask(ix[e] for e in z))
    cycle_ranks.append({'side':m,'pairs':len(rows),'commutator_rank':rank(rows),'full_cycle_dimension':len(ed)-m**3+1})
# Restricted no-go certificate: if every edge's endpoint source had to
# be routed to that edge, a 4-cycle gives zero incidence but nonzero output.
a=(0,0,0);b=(1,0,0);c=(0,1,0);d=(1,1,0);square={(a,0),(a,1),(b,1),(c,0)}
ends=Counter(v for p,j in square for v in (p,shift(p,j,1)))
req(all(n%2==0 for n in ends.values()) and len(square)==4,'linear_routing_no_go_square_certificate')
result={'scope':'CP12 star-port model; exact local update law, signed-boundary phases and routing obstruction; no native physical or Monster necessity claim','inputs':{f:sha256((ROOT/f).read_bytes()).hexdigest() for f in ('monster_gluing_results.json','monster_boundary_inverse_results.json','monster_reconnection_results.json')},'source_encoding':[{ 'h':h,'d':d,'source':SRC[h,d]} for h,d in product(H,D)],'small_exhaustive_census':{'fields':4**8,'distinct_full_boundary_codes':len(extras),'fields_per_boundary':4,'h':CP12['small_boundary_collision']['h']},'networks':network_results,'overlap_commutator_histogram':dict(sorted(cyclehist.items())),'explicit_noncommuting_witness':witness,'commutator_cycle_ranks':cycle_ranks,'checks':dict(sorted(CHECK.items()))}
(ROOT/'monster_local_rewiring_results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'census':result['small_exhaustive_census'],'overlaps':result['overlap_commutator_histogram'],'cycles':cycle_ranks,'checks':result['checks']},sort_keys=True),flush=True)
