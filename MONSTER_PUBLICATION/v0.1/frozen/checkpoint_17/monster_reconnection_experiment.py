"""CP12: exact nearest sextet structure, reversible regrouping and interface tests.
Run beside the retained CP06/07/09/11 JSONs. Python + NumPy + SymPy.
No native dynamics, physical transport or new Monster automorphism assumed.
"""
from pathlib import Path
from itertools import product, combinations, permutations
from collections import Counter
from functools import reduce
from operator import xor
from hashlib import sha256
import json, random
import numpy as np
import sympy as sp
ROOT=Path(__file__).resolve().parent
CP6=json.loads((ROOT/'monster_selection_results.json').read_text())
CP7=json.loads((ROOT/'monster_gluing_results.json').read_text())
CP8=json.loads((ROOT/'monster_boundary_inverse_results.json').read_text())
CP9=json.loads((ROOT/'monster_symmetry_lift_results.json').read_text())
CP11=json.loads((ROOT/'monster_conjugacy_results.json').read_text())
CHECK=Counter(); V=range(8); AX=range(3); H=(1,-1); ALL=(1<<24)-1

def req(x,key,n=1):
    if not x: raise AssertionError(key)
    CHECK[key]+=n

def bits(x):
    while x:
        b=x&-x; yield b.bit_length()-1; x^=b

def mask(xs):return sum(1<<int(x) for x in xs)
def par(x):return x.bit_count()&1
def span(gs):
    s={0}
    for g in gs:s|={g^x for x in s}
    return s

def echelon(rows):
    b={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in b:x^=b[p]
            else:b[p]=x;break
    return b

def rank(rows):return len(echelon(rows))
def nullspace(rows,n):
    b=echelon(rows)
    for p in sorted(b):
        for q in b:
            if q>p and (b[q]>>p)&1:b[q]^=b[p]
    return [(1<<i)|mask(p for p,x in b.items() if (x>>i)&1) for i in range(n) if i not in b]

def pack(a,b,c):return a|(b<<8)|(c<<16)
def apply(cols,w):return reduce(xor,(cols[i] for i in bits(w)),0)
def pm(w,p):return mask(p[i] for i in bits(w))
def codehash(c):return sha256(b''.join(w.to_bytes(3,'little') for w in sorted(c))).hexdigest()
def sgn(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))
star={u:mask(v for v in V if (u^v).bit_count()<=1) for u in V}
C=span(star.values()); D={h:span(mask((u,u^(1<<p[0]),u^(1<<p[0])^(1<<p[1]),u^7)) for u,p in product(V,permutations(AX)) if sgn(p)*(-1)**par(u)==h) for h in H}
G={h:{pack(a^c,b^c,a^b^c) for a,b,c in product(C,C,D[h])} for h in H}
GB={h:tuple(echelon(sorted(G[h])).values()) for h in H}
for h in H:
    req(C==set(CP6['geometric_codes']['star']['words']) and D[h]==set(CP6['geometric_codes']['path'+('+' if h==1 else '-')]['words']),'retained_support_codes')
    req(codehash(G[h])==CP7['retained_golay_hashes'][str(h)],'retained_code_hash')
    req(C&D[h]=={0,255},'complementarity')
    req(all(not par(a&b) for a,b in product(GB[h],repeat=2)) and len(GB[h])==12,'self_duality')
F={(j,b):tuple(8*j+v for v in V if (v>>j)&1==b) for b,j in product(range(2),AX)}
P=[mask(i) for i in F.values()]; req(P==CP11['port_obstruction']['port_masks'],'retained_ports')
# A body diagonal is represented by its smaller endpoint; these are 0,1,2,3.
DS=range(4); switch={}; sextet={}; transversals={}; nearest=[]
for u in DS:
    p=list(range(24)); pairs=[]
    for j in AX:
        a=8*j+(u^(1<<j));b=8*j+(u^(1<<j)^7)
        p[a],p[b]=p[b],p[a];pairs.append(sorted((a,b)))
    switch[u]=tuple(p); S=[pm(x,p) for x in P]; sextet[u]=S
    for j in AX:
        v=u if not (u>>j)&1 else u^7
        req(S[j]==star[v]<<(8*j) and S[j+3]==star[v^7]<<(8*j),'star_switch_identity')
    req(len(set(sum(pairs,[])))==6,'three_disjoint_swaps')
    req({min(a%8,b%8) for a,b in pairs}==set(DS)-{u},'three_other_diagonals')
    r=pack(*[mask((u,u^7))]*3); transversals[u]=r
    for h in H:
        req(all(a|b in G[h] for a,b in combinations(S,2)),'sextet_pair_unions',15)
        req(all((r&t).bit_count()==1 and r^t in G[h] for t in S),'geometric_transversal',6)
    nearest.append({'diagonal':u,'swaps':pairs,'ports':S,'transversal':r})
req({tuple(sorted(x)) for x in sextet.values()}=={tuple(s['sextet']) for s in CP11['port_obstruction']['nearest_sextets']},'CP11_nearest_exact_match')
# Analytic bound uses distinct port cosets at distance four. Independently
# compute distance and classify all axis refinements from length-8 partitions.
axisref=[]; coset_dist={}
for h in H:
    for i,j in combinations(AX,2):
        d=min((P[i]^P[j]^w).bit_count() for w in G[h]);req(d==4,'port_coset_distance4');coset_dist[f'{h}:{i},{j}']=d
    for i in AX:req(P[i]^P[i+3] in G[h],'opposing_coset_equal')
    refs=[]
    tetrads=[w for w in range(256) if w.bit_count()==4 and w<(w^255)]
    # Each chosen tetrad must belong to C from the two-block condition.
    # Exhaust all 35^3 possible axis-preserving sextets directly for each sign.
    for a,b,c in product(tetrads,repeat=3):
        S=[a,b<<8,c<<16,a^255,(b^255)<<8,(c^255)<<16]
        if not all(x|y in G[h] for x,y in combinations(S,2)):continue
        req(a==b==c and a in C,'axis_refinement_theorem')
        score=sum(2*max((S[j]&P[j]).bit_count(),(S[j+3]&P[j]).bit_count()) for j in AX)
        refs.append({'base_tetrad':a,'retained':score})
    req(Counter(x['retained'] for x in refs)=={12:3,18:4},'axis_refinement_census')
    axisref.append({'h':h,'refinements':refs,'candidates':len(tetrads)**3})
# Proper rotations transitively permute the four diagonals; no invariant
# choice. Also show every switched code intersection is exactly the fixed set.
rot=set()
for p,m in product(permutations(AX),V):
    if sgn(p)*(-1)**par(m)!=1:continue
    f=lambda v:mask(p[i] for i in AX if v>>i&1)^m
    pi=tuple(8*p[i]+f(v) for i,v in product(AX,V));r=tuple(min(f(u),f(u)^7) for u in DS);rot.add(r)
    for u in DS:
        req({pm(t,pi) for t in sextet[u]}==set(sextet[r[u]]),'rotation_sextet_equivariance')
req(len(rot)==24 and not any(all(r[u]==u for r in rot) for u in DS),'diagonal_action_S4_no_fixed_choice')
NEW={}; intersects=[]
for h,u in product(H,DS):
    pp=switch[u]; c=NEW[h,u]={pm(w,pp) for w in G[h]}
    pairs=nearest[u]['swaps']
    for active in range(8):
        p=list(range(24))
        for j,(a,b) in enumerate(pairs):
            if active>>j&1:p[a],p[b]=p[b],p[a]
        ov=G[h]&{pm(w,p) for w in G[h]}; fixed={w for w in G[h] if pm(w,p)==w}
        req(ov==fixed and len(ov)==2**(12-active.bit_count()),'active_switch_intersection')
    intersects.append({'h':h,'d':u,'full_switch_intersection':len(c&G[h]),'hash':codehash(c)})
# Classical nearest-sextet lattice operators. Raw scale sqrt(8) as CP10.
# Build independently all 98,280 antipodal short lines of each handed code.
def short_lines(code):
    I=np.eye(24,dtype=np.int64);rows=[]
    for i,j in combinations(range(24),2):
        for s in (-1,1):rows.append(4*(I[i]+s*I[j]))
    for w in sorted(code):
        if w.bit_count()!=8:continue
        ix=list(bits(w))
        for b in range(256):
            if par(b) or b&1:continue
            r=np.zeros(24,dtype=np.int64);r[ix]=[2*(1-2*(b>>k&1)) for k in range(8)];rows.append(r)
    for w in sorted(code):
        r=np.array([1-2*(w>>i&1) for i in range(24)],dtype=np.int64)
        for i in range(24):
            v=r.copy();v[i]*=-3
            if v[0]>0:rows.append(v)
    arr=np.array(rows,dtype=np.int64);req(arr.shape==(98280,24) and np.all(np.sum(arr*arr,axis=1)==32),'short_lines_size_norm',len(arr))
    return arr

def canon(rows):
    r=np.asarray(rows,dtype=np.int64);first=np.argmax(r!=0,axis=1);r=r*np.sign(r[np.arange(len(r)),first])[:,None]
    return {bytes(x) for x in np.asarray(r,dtype=np.int8)}
I=np.eye(24,dtype=np.int64); L3=np.array([[-2,1,1],[1,-2,1],[1,1,-2]],dtype=np.int64);A=np.array([[int((u^v).bit_count()==1) for v in V] for u in V],dtype=np.int64)
B=sp.Matrix(CP9['new_Leech_basis']); Bi=B.inv(); matrices={}; lattice=[]
for u in DS:
    M=np.zeros((8,8),dtype=np.int64)
    for v in (u,u^7):
        ix=list(bits(star[v]));h4=2*np.eye(4,dtype=np.int64)-np.ones((4,4),dtype=np.int64);h4[ix.index(v)]*=-1;M[np.ix_(ix,ix)]=h4
    O2=np.kron(np.eye(3,dtype=np.int64),M);matrices[u]=O2
    req(np.array_equal(O2.T@O2,4*I) and np.array_equal(O2@O2@O2,8*I) and not np.array_equal(O2,2*I),'nearest_order3_orthogonal')
    Cmat=Bi*sp.Matrix(O2.tolist())*B/2;req(all(x.q==1 for x in Cmat) and Cmat.det()==1,'nearest_plus_integral_basis')
    om=Bi*sp.Matrix([8]+[0]*23); omnew=Bi*sp.Matrix((4*O2[:,0]).tolist());req(all(x.q==1 for x in omnew) and any(int(x)%2 for x in omnew-om),'distinguished_quotient_class_moved')
    req(np.array_equal(O2@np.kron(L3,np.eye(8,dtype=np.int64)),np.kron(L3,np.eye(8,dtype=np.int64))@O2),'channel_operator_commutes')
    comm=M@A-A@M;req(sp.Matrix(comm.tolist()).rank()==4,'cube_adjacency_not_preserved')
    # Show the block regrouping is precisely conjugation of a physical-port
    # signed Hadamard by the three coordinate exchanges. Not a code symmetry.
    pp=switch[u];Q=I[:,list(pp)];local=Q@O2@Q
    req(np.array_equal(Q@local@Q,O2),'swap_mix_swap')
    for i,j in product(range(24),repeat=2):
        req((local[i,j]!=0)==any((p>>i&1) and (p>>j&1) for p in P),'local_mixing_support')
    lattice.append({'diagonal':u,'O2':O2.tolist(),'adjacency_commutator_rank_8':4,'selected_transversal':transversals[u],'plus_lattice_det':1,'omega_class_lattice_coordinates_mod2':[int(x)%2 for x in omnew]})
for h in H:
    raw=short_lines(G[h]);base=canon(raw);req(len(base)==98280,'short_lines_distinct')
    for u,O2 in matrices.items():
        r=raw@O2.T;req(not np.any(r%2),'nearest_short_integral');r//=2
        req(canon(r)==base,'nearest_all_short_lines',98280)
    del raw,base
# A new port frame (active coordinate transport) gives a different local
# code on the unchanged physical slots. Even port slopes still form a
# six-symbol code; determine its transfer rather than assume CP08 equality.
def gather(w,ix):return mask(k for k,i in enumerate(ix) if w>>i&1)
def face(w,j,b):return gather(w,F[j,b])
def portword(w,b):return sum(face(w,j,b)<<(4*j) for j in AX)
def slope(f):return (((f&1)^((f>>1)&1)))|(((f&1)^((f>>2)&1))<<1)
def slopes(w,b):return sum(slope(face(w,j,b))<<(2*j) for j in AX)
def weight4(w,b):return sum((1<<j) for j in AX if par(face(w,j,b)))
def compact_out(j,k):return P[j+3]^P[k+3]
expected_domain={t for t in range(4096) if len({par((t>>(4*j))&15) for j in AX})==1}
localres=[]; EVAL={}; EVALold={}; LOCAL={}
for h in H:
    EVALold[h]=[mask(k for k,g in enumerate(GB[h]) if g>>i&1) for i in range(24)]
for (h,u),code in NEW.items():
    fibre={};trans={}; total={}; cp=0
    for w in code:
        req(len({par(face(w,j,b)) for j,b in F})==1,'common_port_parity')
        fibre.setdefault(portword(w,0),[]).append(w)
        p=par(face(w,0,0)); i=slopes(w,0); o=slopes(w,1)
        k=reduce(xor,(face(w,j,b)&1 for j,b in F),0)
        req(total.setdefault((p,i),(o,k))==(o,k),'full_transfer_constants_unique')
        if not weight4(w,0):
            i,o=slopes(w,0),slopes(w,1);req(trans.setdefault(i,o)==o,'slope_transfer_unique');cp+=1
    req(set(fibre)==expected_domain and all(len(ws)==4 for ws in fibre.values()),'new_input_fibres')
    K=span([compact_out(0,1),compact_out(0,2)])
    req(set(fibre[0])==K,'outgoing_kernel_even_constants')
    req(all({v^ws[0] for v in ws}==K for ws in fibre.values()),'all_fibres_translate_kernel',len(fibre))
    req(len(trans)==64 and len(set(trans.values()))==64,'new_slope_transfer_bijection')
    cols=[trans[1<<i] for i in range(6)]
    req(all(trans[i]==apply(cols,i) for i in range(64)),'slope_transfer_linear',64)
    counts=Counter(sum(bool((i>>(2*j))&3)+bool((o>>(2*j))&3) for j in AX) for i,o in trans.items())
    req(counts=={0:1,4:45,6:18},'new_slope_hexacode_weight')
    req(cols==CP8['local_transfer'][str(h)]['columns'],'even_transfer_exact_CP08')
    off,k=total[1,0]; lc=mask(i for i in range(6) if total[0,1<<i][1])
    req(all(total[p,i]==(apply(cols,i)^(off if p else 0),par(lc&i)^(k if p else 0)) for p,i in product(range(2),range(64))),'full_parity_slope_constant_formula',128)
    LOCAL[h,u]=(cols,off,lc,k)
    EVAL[h,u]=[EVALold[h][switch[u][i]] for i in range(24)]
    localres.append({'h':h,'d':u,'incoming_words':len(fibre),'completions':4,'even_slope_columns':cols,'odd_slope_offset':off,'constant_sum_mask':lc,'odd_constant_offset':k,'weight_distribution':dict(counts)})
# Unchanged fixed-interface no-go: compare OLD and transported constraints
# in the same pair of original codeword coefficient spaces. Changed endpoints
# may individually stay old (-1 sentinel) or switch to any diagonal.
def pair_rows(j,a,b,h1,h2):
    ea=EVALold[h1] if a<0 else EVAL[h1,a];eb=EVALold[h2] if b<0 else EVAL[h2,b]
    return [ea[i]^(eb[k]<<12) for i,k in zip(F[j,1],F[j,0])]
pairhist=Counter(); pairwitness={}; coh=Counter()
for j,h1,h2,a,b in product(AX,H,H,range(-1,4),range(-1,4)):
    old=pair_rows(j,-1,-1,h1,h2);new=pair_rows(j,a,b,h1,h2)
    req(rank(old)==rank(new)==4,'two_cell_rank4')
    loss=rank(old+new)-4
    expected=0 if a==b==-1 else 1 if min(a,b)==-1 else None
    if a>=0 and b>=0:
        aligned=(b==min(a^(1<<j),a^(1<<j)^7))
        expected=1 if aligned else 2
        coh['aligned' if aligned else 'unaligned']+=1
    req(loss==expected,'two_cell_intersection_exact')
    pairhist[loss]+=1
    if loss and str(loss) not in pairwitness:
        v=next(x for x in nullspace(old,24) if any(par(x&r) for r in new))
        pairwitness[str(loss)]={'axis':j,'h':[h1,h2],'diagonals':[a,b],'old_state_coefficients':v,'old_words':[apply(GB[h1],v&4095),apply(GB[h2],v>>12)],'violated_new_rows':[i for i,r in enumerate(new) if par(v&r)]}
# A coherent switch slot on each shared face means diagonal labels change
# by the corresponding reflection; on a connected box exactly four fields.
for u,j in product(DS,AX):
    r=min(u^(1<<j),u^(1<<j)^7)
    v=next(v for v in V if (v>>j)&1 and switch[u][8*j+v]!=8*j+v)
    w=v^(1<<j);req(switch[r][8*j+w]!=8*j+w,'aligned_slot_reflection')
# Global network tests. Choices of diagonal and chirality are arbitrary.
def cells(shape):return list(product(*(range(n) for n in shape)))
def shift(c,j,d):return tuple(x+(d if i==j else 0) for i,x in enumerate(c))
def network(shape,h,d,project=False):
    cs=cells(shape);idx={c:i for i,c in enumerate(cs)};n=len(cs);ss=sum(shape[i]*shape[j] for i,j in combinations(AX,2));rows=[];ext=[];edges=[]
    for c in cs:
        k=idx[c];ev=EVAL[h[c],d[c]]
        for j,b in F:
            v=shift(c,j,2*b-1)
            if v not in idx:ext.extend(ev[i]<<(12*k) for i in F[j,b])
            elif b:
                m=idx[v];e=EVAL[h[v],d[v]];edges.append((c,v,j))
                rows.extend((ev[i]<<(12*k))^(e[l]<<(12*m)) for i,l in zip(F[j,1],F[j,0]))
    rk=rank(rows); dim=12*n-rk; expect=2*n+3*ss+1; req(dim==expect,'network_dimension_formula')
    require_kernel=2*n-ss+1
    ker=nullspace(rows+ext,12*n)
    req(len(ker)==require_kernel,'network_zero_boundary_cycle_rank')
    req(rank(rows+ext)-rk==4*ss,'network_boundary_rank')
    req(len(rows)-rk==require_kernel,'network_constraint_dependencies')
    # Build all elementary square modes directly in physical-slot words and
    # convert to original coefficient basis. They must span exact kernel.
    lookup={h:{apply(GB[h],i):i for i in range(4096)} for h in H}
    modes=[]
    for c in cs:
        for j,k in combinations(AX,2):
            cj=shift(c,j,1);ck=shift(c,k,1);cjk=shift(cj,k,1)
            if cjk not in idx:continue
            word=0
            for x,m in [(c,P[j+3]^P[k+3]),(cj,P[j]^P[k+3]),(ck,P[j+3]^P[k]),(cjk,P[j]^P[k])]:
                word|=lookup[h[x]][pm(m,switch[d[x]])]<<(12*idx[x])
            req(all(not par(row&word) for row in rows+ext),'explicit_square_mode')
            modes.append(word)
    req(rank(modes)==require_kernel,'square_modes_span_kernel')
    if project:
        ns=nullspace(rows,12*n)
        req(all(rank((w>>(12*i))&4095 for w in ns)==12 for i in range(n)),'all_local_states_extend',n)
        bd=[mask(i for i,row in enumerate(ext) if par(row&w)) for w in ns]; bb=tuple(echelon(bd).values())
        req(len(bb)==4*ss and all(not par(a&b) for a,b in product(bb,repeat=2)),'boundary_self_dual')
        # Test phase descent on square generators against global basis; q(k)=0,
        # b(k,x)=0, a(k,x,y)=0. Triple vanishing is checked on all chosen pairs
        # via internal cancellations in proof; sample actual coefficient states.
        def localwords(w):return [pm(apply(GB[h[c]],(w>>(12*i))&4095),switch[d[c]]) for i,c in enumerate(cs)]
        for z in modes:
            zz=localwords(z);req(sum(w.bit_count() for w in zz)//4%2==0,'cycle_square_phase_zero')
            for x in ns:
                xx=localwords(x);req(sum((a&b).bit_count() for a,b in zip(zz,xx))//2%2==0,'cycle_commutator_zero')
            for x,y in zip(ns,reversed(ns)):
                req(sum((a&b&c).bit_count() for a,b,c in zip(zz,localwords(x),localwords(y)))%2==0,'cycle_associator_sample_zero')
    return {'shape':shape,'cells':n,'dimension':dim,'old_dimension':n+3*ss+sum(shape)-1,'boundary_dim':4*ss,'zero_boundary_dim':require_kernel,'old_zero_boundary_dim':(shape[0]-1)*(shape[1]-1)*(shape[2]-1),'square_modes':len(modes),'full_projection_checks':project}
rng=random.Random(314159265);nets=[]
for shape in [(1,1,1),(2,1,1),(2,2,1),(2,2,2),(2,3,4),(3,3,3),(4,4,4),(6,6,6)]:
    cs=cells(shape)
    for it in range(3 if len(cs)<=64 else 1):
        h={c:rng.choice(H) for c in cs};d={c:rng.choice(tuple(DS)) for c in cs}
        nets.append(network(shape,h,d,project=len(cs)<=27 and it==0))
# Exhaust all 4^2 x 2^2 pair assignments already done; verify every diagonal
# arrangement of a four-cell plaquette (with independently assigned signs).
cs=cells((2,2,1))
for choice in product(DS,repeat=4):
    network((2,2,1),dict(zip(cs,[1,-1,-1,1])),dict(zip(cs,choice)))
# Complete labelled boundary description in parity, slopes and constants.
# For even p the old CP08 slope map is unchanged exactly. For odd p each
# choice adds an affine, two-bit-selectable source. Internal constant bits
# are ordinary incidence variables: only the total exterior sum matters.
for h in H:
    off=[LOCAL[h,d][1] for d in DS]; lc=[LOCAL[h,d][2] for d in DS]
    req(reduce(xor,off,0)==0 and rank([x^off[0] for x in off])==2,'odd_offset_affine_in_diagonal')
    E=CP8['hexacode']['moving_plane_basis'];req({x^off[0] for x in off}==span(E),'odd_source_exact_balanced_plane')
    cols=LOCAL[h,0][0];req({apply(cols,x)^x for x in range(64)}==span(E),'old_transfer_increment_exact_balanced_plane')
    req(reduce(xor,lc,0)==0 and rank([x^lc[0] for x in lc])==2,'constant_functional_affine_in_diagonal')

def boundary_slots(shape):
    cs=cells(shape)
    return ([(c,j) for c in cs for j in AX if c[j]==0],[(c,j) for c in cs for j in AX if c[j]==shape[j]-1])
def sweep(shape,h,d,p,ins):
    cs=cells(shape); a,b=boundary_slots(shape); given=dict(zip(a,[(ins>>(2*k))&3 for k in range(len(a))]));out={};kappa=0
    for c in cs:
        inp=sum((out[shift(c,j,-1),j] if c[j] else given[c,j])<<(2*j) for j in AX)
        T,off,L,k=LOCAL[h[c],d[c]];o=apply(T,inp)^(off if p else 0)
        kappa^=par(L&inp)^(k if p else 0)
        for j in AX:out[c,j]=(o>>(2*j))&3
    return sum(out[v]<<(2*i) for i,v in enumerate(b)),kappa

def boundary_basis(shape,h,d):
    cs=cells(shape);idx={c:i for i,c in enumerate(cs)};rows=[]; ext=[]
    for c in cs:
        k=idx[c];ev=EVAL[h[c],d[c]]
        for j,b in F:
            v=shift(c,j,2*b-1)
            if v not in idx:ext.extend(ev[i]<<(12*k) for i in F[j,b])
            elif b:rows.extend((ev[i]<<(12*k))^(EVAL[h[v],d[v]][l]<<(12*idx[v])) for i,l in zip(F[j,1],F[j,0]))
    ns=nullspace(rows,12*len(cs));bd=[mask(i for i,row in enumerate(ext) if par(row&w)) for w in ns]
    # canonical reduced rows for exact equality
    bs=echelon(bd)
    for p in sorted(bs):
        for q in bs:
            if q>p and bs[q]>>p&1:bs[q]^=bs[p]
    return tuple(sorted(bs.values()))

def actual_sweep_boundary(shape,h,d):
    cs=cells(shape); a,b=boundary_slots(shape);s=len(a);pos={};k=0
    for c in cs:
        for j,v in F:
            if c[j] == (shape[j]-1 if v else 0):pos[c,j,v]=k;k+=1
    bb=[]
    def construct(p,inp,free):
        out,const=sweep(shape,h,d,p,inp); raw=[0]*(2*s)
        for k,(c,j) in enumerate(a):raw[pos[c,j,0]]=(inp>>(2*k))&3
        for k,(c,j) in enumerate(b):raw[pos[c,j,1]]=(out>>(2*k))&3
        consts=free|((const^par(free))<<(2*s-1)); word=0
        for i,v in enumerate(raw):
            c=(consts>>i)&1;r=v&1;t=(v>>1)&1
            f=c|((c^r)<<1)|((c^t)<<2)|((c^r^t^p)<<3);word|=f<<(4*i)
        return word
    bb=[construct(0,1<<i,0) for i in range(2*s)]+[construct(0,0,1<<i) for i in range(2*s-1)]+[construct(1,0,0)]
    bs=echelon(bb)
    for p in sorted(bs):
        for q in bs:
            if q>p and bs[q]>>p&1:bs[q]^=bs[p]
    return tuple(sorted(bs.values()))

source_rank=[];collision=None;small_collision=None
for shape in [(1,1,1),(2,1,1),(2,2,1),(2,2,2),(3,3,3),(4,4,4),(6,6,6)]:
    cs=cells(shape);N=len(cs);h={c:rng.choice(H) for c in cs};S=len(boundary_slots(shape)[0]);z={c:0 for c in cs}
    b0,k0=sweep(shape,h,z,1,0);cols=[]
    def decode(v):return {c:(v>>(2*i))&3 for i,c in enumerate(cs)}
    for i in range(2*N):cols.append(sweep(shape,h,decode(1<<i),1,0)[0]^b0)
    kernel=nullspace([mask(i for i,x in enumerate(cols) if (x>>j)&1) for j in range(2*S)],2*N)
    for _ in range(64):
        v=rng.getrandbits(2*N);d=decode(v)
        req(sweep(shape,h,d,1,0)[0]==b0^apply(cols,v),'global_source_affine')
        if N<=27 and _<2:req(boundary_basis(shape,h,d)==actual_sweep_boundary(shape,h,d),'explicit_boundary_equals_sweep')
    req(len(kernel)==2*N-rank(cols),'source_nullity')
    dep=(shape[0]-1)*(shape[1]-1)*(shape[2]-1)
    req(len(kernel)==2*dep,'source_kernel_line_sum_theorem')
    source_rank.append({'shape':shape,'h':[h[c] for c in cs],'unknown_diagonal_bits':2*N,'output_slope_bits':2*S,'offset_map_rank':rank(cols),'offset_kernel_dimension':len(kernel)})
    if shape in ((2,2,2),(4,4,4)):
        # At least three fields share the same slope offset; two must also
        # share the one remaining constant-sum bit. Verify full binary boundary
        # equality independently by nullspace projection, not just that bit.
        seen={}
        for v in (0,kernel[0],kernel[1],kernel[0]^kernel[1]):
            d=decode(v);b,k=sweep(shape,h,d,1,0);req(b==b0,'kernel_same_odd_offset')
            if k in seen:
                w=seen[k];d2=decode(w)
                B1=boundary_basis(shape,h,d);B2=boundary_basis(shape,h,d2)
                req(v!=w and B1==B2==actual_sweep_boundary(shape,h,d),'full_boundary_collision')
                witness={'shape':shape,'h':[h[c] for c in cs],'diagonal_field_a':[d2[c] for c in cs],'diagonal_field_b':[d[c] for c in cs],'differing_cells':sum(d[c]!=d2[c] for c in cs),'odd_offset':b,'constant_sum':k,'boundary_basis_sha256':sha256(b''.join(x.to_bytes((8*S+7)//8,'little') for x in B1)).hexdigest(),'boundary_dim':len(B1)}
                if shape==(2,2,2):small_collision=witness
                else:collision=witness
                break
            seen[k]=v
        req((small_collision if shape==(2,2,2) else collision) is not None,'collision_found')
result={'scope':'conditional frame regrouping, code and lattice checks, new normal interface; not a native physical operation or Monster necessity theorem','inputs':{f:sha256((ROOT/f).read_bytes()).hexdigest() for f in ['monster_selection_results.json','monster_gluing_results.json','monster_boundary_inverse_results.json','monster_symmetry_lift_results.json','monster_conjugacy_results.json']},'nearest':nearest,'axis_refinements':axisref,'port_coset_distances':coset_dist,'switch_intersections':intersects,'nearest_lattice_ops':lattice,'new_local_transfers':localres,'pair_intersection_loss_histogram':dict(sorted(pairhist.items())),'pair_witnesses':pairwitness,'pair_alignment_counts':dict(coh),'networks':nets,'source_rank':source_rank,'boundary_collision':collision,'small_boundary_collision':small_collision,'checks':dict(sorted(CHECK.items()))}
(ROOT/'monster_reconnection_results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('CP12 checks:',json.dumps(dict(sorted(CHECK.items())),sort_keys=True),flush=True)
