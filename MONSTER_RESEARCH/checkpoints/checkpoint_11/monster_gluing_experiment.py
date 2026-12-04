"""Checkpoint 07: exact open cubical web gluing, Python >=3.10, stdlib.
Run from extracted archive: python monster_gluing_experiment.py > result.json
Two explicitly different attachments are tested, neither is a native dynamical law.
"""
from collections import Counter, deque
from itertools import product, permutations, combinations
from functools import reduce
from operator import xor
from pathlib import Path
from hashlib import sha256
import json, random

ROOT=Path(__file__).resolve().parent
INPUT=ROOT/'monster_selection_results.json'
CP=json.loads(INPUT.read_text())
CHECK=Counter()
V=range(8); AX=range(3); ALL=255; HS=(1,-1)

def require(ok,key):
    if not ok: raise AssertionError(key)
    CHECK[key]+=1

def mask(xs): return sum(1<<x for x in xs)
def inds(x):
    while x:
        b=x&-x; yield b.bit_length()-1; x^=b

def combine(bs,x): return reduce(xor,(bs[i] for i in inds(x)),0)
def span(bs):
    s={0}
    for x in bs: s|={x^y for y in s}
    return frozenset(s)
def echelon(rows):
    b={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in b: x^=b[p]
            else: b[p]=x; break
    return b

def rank(rows): return len(echelon(rows))
def reduced(rows):
    b=echelon(rows)
    for p in sorted(b):
        for q in b:
            if q>p and b[q]>>p&1: b[q]^=b[p]
    return b

def nullspace(rows,n):
    b=reduced(rows); free=[i for i in range(n) if i not in b]
    return [ (1<<i)|mask(p for p,x in b.items() if x>>i&1) for i in free ]

def parity(x): return x.bit_count()%2
def translate(w,p): return mask(v^p for v in inds(w))
def pack(a,b,c): return a|(b<<8)|(c<<16)
def psign(p): return (-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))
def iparity(c): return sum(c)%2
def pvec(c): return mask(j for j in AX if c[j]%2)
def shift(c,j,d=1): return tuple(x+(d if i==j else 0) for i,x in enumerate(c))
def wordhash(code): return sha256(b''.join(w.to_bytes(3,'little') for w in sorted(code))).hexdigest()

# Reconstruct the retained support codes without taking the old generators on faith.
stars={mask(v for v in V if (v^u).bit_count()<=1) for u in V}
paths={h:set() for h in HS}
for u,p in product(V,permutations(AX)):
    a=u^(1<<p[0]); b=a^(1<<p[1]); h=psign(p)*(-1)**parity(u)
    paths[h].add(mask((u,a,b,u^7)))
C=span(stars); D={h:span(paths[h]) for h in HS}
I=frozenset({0,105,150,255})
require(D[1]&D[-1]==I,'chiral_intersection')
for name,c in [('star',C),('path+',D[1]),('path-',D[-1])]:
    require(c==set(CP['geometric_codes'][name]['words']),'checkpoint06_code_reconstruction')
CB=CP['geometric_codes']['star']['basis']
DB={h:CP['geometric_codes']['path'+('+' if h==1 else '-')]['basis'] for h in HS}
GB={h:[pack(a,0,a) for a in CB]+[pack(0,a,a) for a in CB]+[pack(a,a,a) for a in DB[h]] for h in HS}
G={h:span(GB[h]) for h in HS}
for h in HS:
    require(len(G[h])==4096 and Counter(x.bit_count() for x in G[h])=={0:1,8:759,12:2576,16:759,24:1},'reconstructed_Golay')
    require(all(parity(x&y)==0 for x,y in product(GB[h],repeat=2)),'self_duality')
    expected=next(x['sha256_words'] for x in CP['rotation_selection']['codes'] if x['moving']=='star' and x['fixed']==('path+' if h==1 else 'path-') and x['channel_swap'])
    require(wordhash(G[h])==expected,'checkpoint06_Golay_hash')
require(len(G[1]&G[-1])==1024,'Golay_intersection_size')
for p in V:
    require({translate(x,p) for x in C}==C,'star_parity_translation')
    for h in HS: require({translate(x,p) for x in D[h]}==D[h*(-1)**parity(p)],'chiral_parity_translation')

F={(j,b):mask(v for v in V if v>>j&1==b) for j,b in product(AX,range(2))}
projection={}
for name,c in [('star',C),('plus',D[1]),('minus',D[-1])]:
    for f,m in F.items():
        d={w&m:w for w in c}
        require(len(d)==16,'scalar_face_bijection')
        projection[name,f]=d
for h in HS:
    for m in F.values():
        m24=pack(m,m,m)
        require(len({w&m24 for w in G[h]})==4096,'full_face_bijection')

def transport(w,h,k,j,b):
    if h==k: return w
    return projection['plus' if k==1 else 'minus',(j,b)][w&F[j,b]]

# Convenient bases of the fixed intersection and the two chiral quotients.
Qbasis={1:[255,105,29,39],-1:[255,105,53,141]}
coords={h:{combine(Qbasis[h],i):i for i in range(16)} for h in HS}
M=[1,2,4,8]; R=[1,2,12,4]; R2=[1,2,8,12]
face_table=[]
for j,b in product(AX,range(2)):
    cols=[coords[-1][transport(w,1,-1,j,b)] for w in Qbasis[1]]
    require(cols[:2]==[1,2] and [x&12 for x in cols]==[x&12 for x in [M,R,R2][j]],'quotient_transport_is_C3')
    for h,w in product(HS,D[1]):
        # test both directions by actual face map, with source in correct code
        w=combine(Qbasis[h],coords[1][w]); z=transport(w,h,-h,j,b)
        require(transport(z,-h,h,j,b)==w,'face_transport_inverse')
    face_table.append({'axis':j,'face_parity':b,'plus_to_minus_columns':cols,'quotient_columns':[x>>2 for x in cols[2:]]})

# Plaquette holonomy: absolute-parity frames, both opposite edges use same face parity.
plaquette_counts=Counter(); hol_examples={}
for i,j in combinations(AX,2):
    for bi,bj in product(range(2),repeat=2):
        for signs in product(HS,repeat=4):
            fixed=[]; result_map={}
            for w in D[signs[0]]:
                z=w
                for k,(ax,b) in enumerate(((i,bi),(j,bj),(i,bi),(j,bj))):
                    z=transport(z,signs[k],signs[(k+1)%4],ax,b)
                result_map[w]=z
                if z==w: fixed.append(w)
            # uniform or a single straight division; nonflat = odd minority or checkerboard
            flat=(signs[0]==signs[1] and signs[2]==signs[3]) or (signs[0]==signs[3] and signs[1]==signs[2])
            require(set(fixed)==(D[signs[0]] if flat else I),'plaquette_full_fixed_space')
            # Independently compare quotient exponent obtained by signed transitions.
            exponent=sum((1 if signs[k]==1 else -1)*ax for k,ax in enumerate((i,j,i,j)) if signs[k]!=signs[(k+1)%4])%3
            qmat=[M,R,R2][exponent]
            for w,z in result_map.items():
                c=coords[signs[0]][w]; cz=coords[signs[0]][z]
                require(cz>>2==combine(qmat,c&12)>>2,'plaquette_quotient_exponent')
            require((exponent==0)==flat,'flat_iff_zero_exponent')
            plaquette_counts['flat' if flat else 'nonflat']+=1
            if i==0 and j==1 and bi==bj==1 and signs[0]==1:
                hol_examples[''.join('+' if h==1 else '-' for h in signs)]={'quotient_exponent':exponent,'fixed_words':sorted(fixed)}

# All cells of a rectangular box. Physical signs are in local 0/1 frames.
def cells_of(shape): return list(product(*(range(n) for n in shape)))
def flat_field(cells,tau):
    return any(all(len({tau[c] for c in cells if c[j]==k})==1 for k in sorted({c[j] for c in cells})) for j in AX)
def full_propagate(shape,tau):
    cells=cells_of(shape); S=set(cells); root=cells[0]; accepted=[]; maps=[]
    for w in D[tau[root]]:
        assigned={root:w}; q=deque([root]); good=True
        while q:
            c=q.popleft()
            for j,step in product(AX,(-1,1)):
                d=shift(c,j,step)
                if d not in S: continue
                b=(c[j]+(step==1))%2
                z=transport(assigned[c],tau[c],tau[d],j,b)
                if d in assigned:
                    if assigned[d]!=z: good=False
                else: assigned[d]=z; q.append(d)
        if good:
            accepted.append(w); maps.append(tuple(assigned[c] for c in cells))
    return accepted,maps

def absolute_rank(shape,tau,moving_only=False):
    # Independent global vertex formulation: put three bits at each physical
    # vertex, impose parity checks from each cell (no transfer matrices used).
    cells=cells_of(shape); vertices=cells_of(tuple(n+1 for n in shape)); ix={v:i for i,v in enumerate(vertices)}
    rows=[]
    for c in cells:
        h=tau[c]*(-1)**iparity(c)
        gs=GB[h][:8] if moving_only else GB[h]
        loc=[3*ix[tuple(c[j]+((v>>j)&1) for j in AX)]+a for a in AX for v in V]
        rows.extend(mask(loc[i] for i in inds(w)) for w in gs)
    return 3*len(vertices)-rank(rows)

# Normal-only attachment: coefficient space of 12 independent bits per cell.
# A coordinate appears in at most one equality. Each row is one matching bit.
EVAL={h:[mask(k for k,g in enumerate(GB[h]) if g>>i&1) for i in range(24)] for h in HS}
corner_masks={p:pack(*(F[j,(p>>j)&1] for j in AX)) for p in V}
const_mask=lambda vals:pack(*(reduce(xor,(F[j,b] for b in range(2) if vals>>(2*j+b)&1),0) for j in AX))
constant_words={const_mask(vals) for vals in range(64) if len({((vals>>(2*j))^(vals>>(2*j+1)))&1 for j in AX})==1}
require(len(constant_words)==16,'constant_face_space_size')
for h in HS:
    require({const_mask(vals) for vals in range(64)}&G[h]==constant_words,'constant_face_space_exact')
    for p,m in corner_masks.items():
        require(m in G[h],'corner_dodecad')
        require({w for w in G[h] if not w&m}=={0,m^((1<<24)-1)},'corner_projection_kernel')
        # Every constant assignment to the incoming faces extends to a constant-face word.
        require(len({w&m for w in constant_words})==8,'constant_incoming_face_extension')
        require(len({w&m for w in G[h]})==2048,'corner_projection_rank11')

def normal_rows(shape,tau,mode='normal'):
    cells=cells_of(shape); ix={c:i for i,c in enumerate(cells)}
    hs={c:tau[c]*(-1)**iparity(c) for c in cells}
    rows=[]; labels=[]
    for c in cells:
        for j in AX:
            d=shift(c,j)
            if d not in ix: continue
            channels=[j] if mode=='normal' else [a for a in AX if a!=j]
            for a in channels:
                for v in V:
                    if not v>>j&1: continue
                    rows.append((EVAL[hs[c]][8*a+v]<<(12*ix[c]))^(EVAL[hs[d]][8*a+(v^(1<<j))]<<(12*ix[d])))
                    labels.append((c,d,j,a,v))
    return cells,rows,labels

def normal_test(shape,tau,check_projections=True,check_dependencies=True):
    cells,rows,labels=normal_rows(shape,tau); n=12*len(cells)
    rk=rank(rows); dep= (shape[0]-1)*(shape[1]-1)*(shape[2]-1)
    S=sum(shape[i]*shape[j] for i,j in combinations(AX,2))
    require(len(rows)==12*len(cells)-4*S,'normal_constraint_count')
    require(len(rows)-rk==dep,'normal_dependency_dimension')
    require(n-rk==4*S+dep,'normal_dimension_formula')
    if check_dependencies:
        # Explicit local relation for each 2x2x2 block of cells: sum all its internal interface rows.
        candidates=[]; index={label:i for i,label in enumerate(labels)}
        for c in cells_of(tuple(x-1 for x in shape)):
            bset={tuple(c[j]+((v>>j)&1) for j in AX) for v in V}
            sel=[]
            for u in sorted(bset):
                for j in AX:
                    d=shift(u,j)
                    if d in bset:
                        sel.extend(index[(u,d,j,j,v)] for v in V if v>>j&1)
            require(len(sel)==48 and reduce(xor,(rows[i] for i in sel),0)==0,'explicit_2x2x2_dependency')
            candidates.append(mask(sel))
        require(len(candidates)==dep and rank(candidates)==dep,'local_dependencies_form_basis')
    if check_projections:
        ns=nullspace(rows,n)
        require(len(ns)==n-rk,'normal_nullspace_dimension')
        # Verify each row against each basis vector on small/medium boxes.
        if n<=768:
            require(all(not parity(a&b) for a in rows for b in ns),'normal_nullspace_verification')
        for i in range(len(cells)):
            require(rank((w>>(12*i))&4095 for w in ns)==12,'normal_all_local_words_extend')
    return {'cells':len(cells),'variables':n,'interface_rows':len(rows),'rank':rk,'dependencies':dep,'dimension':n-rk,'all_local_words_checked':check_projections}

# Normal gluing also gives a self-dual boundary code. The exterior port bits
# are deliberately distinct even when their cell faces meet at a physical vertex.
def boundary_code(shape,tau):
    cells,rows,_=normal_rows(shape,tau); S=set(cells)
    hs={c:tau[c]*(-1)**iparity(c) for c in cells}; ext=[]
    for k,c in enumerate(cells):
        for j,b in product(AX,range(2)):
            if shift(c,j,2*b-1) not in S:
                ext.extend(EVAL[hs[c]][8*j+v]<<(12*k) for v in V if v>>j&1==b)
    ns=nullspace(rows,12*len(cells))
    pro=[mask(i for i,a in enumerate(ext) if parity(w&a)) for w in ns]
    R=tuple(sorted(reduced(pro).values()))
    require(len(ext)==8*sum(shape[i]*shape[j] for i,j in combinations(AX,2)),'boundary_length')
    require(len(R)*2==len(ext),'boundary_half_rank')
    require(all(not parity(a&b) for a,b in product(R,repeat=2)),'boundary_self_orthogonality')
    require(len(ns)-len(R)==(shape[0]-1)*(shape[1]-1)*(shape[2]-1),'boundary_kernel_dimension')
    return R,len(ext)

def boundary_hash(R,n):
    return sha256(b''.join(w.to_bytes((n+7)//8,'little') for w in R)).hexdigest()

# Exhaust every 2x2x2 assignment, independently check full gluing by rank and
# face transport, enumerate fixed fields in the unselected-sign union.
shape=(2,2,2); cells=cells_of(shape); census=Counter(); fixed_union=set(); flat_maps=[]; boundary_census={}
for hs in product(HS,repeat=len(cells)):
    tau=dict(zip(cells,hs)); flat=flat_field(cells,tau)
    ws,maps=full_propagate(shape,tau)
    require(len(ws)==(16 if flat else 4),'eight_cell_propagation_census')
    require(absolute_rank(shape,tau)==(12 if flat else 10),'eight_cell_independent_global_rank')
    normal_test(shape,tau)
    R,nn=boundary_code(shape,tau); boundary_census[hs]=R
    fixed_union.update(maps); census['flat' if flat else 'nonflat']+=1
    if flat: flat_maps.append(list(hs))
require(census=={'flat':8,'nonflat':248},'eight_cell_flat_census')
require(len(fixed_union)==100,'eight_cell_unselected_fixed_field_count')
require(len(set(boundary_census.values()))==256,'eight_cell_boundary_identifies_all_sign_assignments')
for hs,R in boundary_census.items():
    for j in range(8):
        if hs[j]==-1: continue # unordered pairs once
        other=tuple(-h if i==j else h for i,h in enumerate(hs))
        require(rank(R+boundary_census[other])-len(R)==2,'eight_cell_single_flip_boundary_codimension_two')

require(absolute_rank(shape,dict.fromkeys(cells,1),True)==8+27,'eight_cell_moving_only_dimension')

# More independent finite rank tests, including random signs and unbounded-size trend.
rng=random.Random(271828)
large=[]
for shape in [(1,1,1),(2,1,1),(4,1,1),(2,2,1),(2,3,4),(3,3,3),(4,4,4),(6,6,6),(8,8,8)]:
    cells=cells_of(shape); rec={'shape':list(shape),'cells':len(cells),'vertices':(shape[0]+1)*(shape[1]+1)*(shape[2]+1),'models':{}}
    choices={
        'uniform_local_h':{c:(-1)**iparity(c) for c in cells},
        'checkerboard_local_h':dict.fromkeys(cells,1),
        'layered_tau':{c:(-1)**(c[0]//2) for c in cells},
        'random_tau':{c:rng.choice(HS) for c in cells},
        'one_tau_defect':{c:-1 if c==cells[0] else 1 for c in cells},
    }
    require(absolute_rank(shape,choices['random_tau'],True)==8+rec['vertices'],'moving_only_growth_formula')
    for label,tau in choices.items():
        flat=flat_field(cells,tau); dim=absolute_rank(shape,tau)
        require(dim==(12 if flat else 10),'larger_box_independent_full_rank')
        require(len(full_propagate(shape,tau)[0])==(16 if flat else 4),'larger_box_propagation')
        nr=normal_test(shape,tau,check_projections=(len(cells)<=216 or label=='random_tau'))
        rec['models'][label]={'full_dimension':dim,'flat_tau':flat,'normal':nr}
    large.append(rec)

# Sample interior and corner sign defects in larger boundary codes, not an
# exhaustive sign-census at these sizes. Store canonical boundary signatures.
boundary_larger=[]
for shape in [(1,1,1),(2,1,1),(2,2,1),(3,3,3),(4,4,4)]:
    cells=cells_of(shape); tau=dict.fromkeys(cells,1); R,n=boundary_code(shape,tau)
    rec={'shape':list(shape),'boundary_length':n,'boundary_dimension':len(R),'base_boundary_sha256':boundary_hash(R,n),'single_flips':[]}
    for c in sorted({cells[0],cells[-1],tuple(x//2 for x in shape)}):
        other=tau.copy(); other[c]*=-1; Q,m=boundary_code(shape,other)
        require(m==n and rank(R+Q)-len(R)==2,'larger_single_flip_boundary_codimension_two')
        rec['single_flips'].append({'cell':list(c),'intersection_codimension':2,'boundary_sha256':boundary_hash(Q,n)})
    boundary_larger.append(rec)

# Single-cell seed does not propagate the missing constraints if all other cells
# use K only: 4 extra constraints on the diagonal 8-bit field of that one cell.
seed_checks=[]
for shape in [(2,2,2),(3,3,3),(4,4,4)]:
    cells=cells_of(shape); vertices=cells_of(tuple(n+1 for n in shape)); ix={v:i for i,v in enumerate(vertices)}
    rows=[]; seed=cells[0]
    for c in cells:
        loc=[3*ix[tuple(c[j]+((v>>j)&1) for j in AX)]+a for a in AX for v in V]
        rows.extend(mask(loc[i] for i in inds(w)) for w in (GB[1] if c==seed else GB[1][:8]))
    dim=3*len(vertices)-rank(rows)
    require(dim==8+len(vertices)-4,'one_completed_seed_no_diagonal_propagation')
    seed_checks.append({'shape':list(shape),'dimension':dim})

out={'scope':'Conditional cubical lattice attachment. No physical packing, native recurrence, or Monster necessity is derived.',
    'input_checkpoint06_sha256':sha256(INPUT.read_bytes()).hexdigest(),
    'retained_golay_hashes':{str(h):wordhash(G[h]) for h in HS},
    'face_transport_table':face_table,'plaquette_census':dict(plaquette_counts),'plaquette_examples':hol_examples,
    'exhaustive_2x2x2':{'sign_assignments':256,'flat':census['flat'],'nonflat':census['nonflat'],'flat_tau_assignments_in_cell_order':flat_maps,'distinct_fixed_fields_with_unselected_sign':len(fixed_union),'distinct_full_fields_with_unselected_sign':256*len(fixed_union),'normal_dimension_all_signs':49,'distinct_boundary_codes':len(set(boundary_census.values())),'boundary_length':96,'boundary_dimension':48,'boundary_hashes':[{'tau':list(hs),'sha256':boundary_hash(R,96)} for hs,R in boundary_census.items()]},
    'larger_boxes':large,'boundary_larger':boundary_larger,'moving_only_one_seed':seed_checks,'checks':dict(sorted(CHECK.items()))}
print(json.dumps(out,indent=2,sort_keys=True))
