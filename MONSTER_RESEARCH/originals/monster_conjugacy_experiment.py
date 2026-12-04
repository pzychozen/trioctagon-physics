"""CP11: constructive conjugacy in the retained CP10 Griess representation.
Requires Python, NumPy, SciPy, SymPy. Run beside the preserved checkpoints.
Column-vector convention: the rightmost action is applied first.
All integer computations are exact with checked bounds. No mmgroup dependency.
"""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix
ROOT=Path(__file__).resolve().parent
cp=json.loads((ROOT/'monster_triality_results.json').read_text())
# Reuse exact construction definitions; no writing to predecessor files.
src=(ROOT/'monster_triality_experiment.py').read_text()
src=src.replace('ROOT=Path(__file__).resolve().parent',"ROOT=Path(__file__).resolve().parent")
a=src.index('for a in range(M):\n    dz=WW[a]');b=src.index('raw=[]',a)
c=src.index('for i,col in mono.items():',b);d=src.index('gens=[tuple(p)',c)
exec(src[:a]+src[b:c]+src[d:src.index('units=1<<',d)])
assert GB==cp['code_basis'] and Xd==[tuple(x) for x in cp['source_xd_signed_labels']]
rr=[];cc=[];vv=[]
for i,col in mono.items():
    for j,v in col:rr.append(j);cc.append(i);vv.append(v)
rr=np.concatenate([np.array(rr)]+[np.repeat(ids,64) for _,ids,_,_ in blocks]);cc=np.concatenate([np.array(cc)]+[np.tile(ids,64) for _,ids,_,_ in blocks]);vv=np.concatenate([np.array(vv)]+[m.ravel() for _,_,m,_ in blocks]);tau8=csr_matrix((vv,(rr,cc)),shape=(DIM,DIM));del rr,cc,vv
metric=np.ones(DIM,dtype=np.int64);metric[24:300]=2
tr=tau8.T.tocoo();taui8=csr_matrix((tr.data*metric[tr.col]//metric[tr.row],(tr.row,tr.col)),shape=(DIM,DIM));del tr
print('tau built',flush=True)
base_raw=(BN@np.array([[(w>>j)&1 for w in Back] for j in range(N)],dtype=np.int64)).T
Ukeys=[None]*300
for ij,k in Ui.items():Ukeys[k]=ij
pc=pc.astype(np.int64)
class Clifford:
    def __init__(self,O2,cols=None,origin=None,denom=None,phases=0):
        self.O2=np.asarray(O2,dtype=np.int64)
        assert not np.any(base_raw@self.O2.T%2)
        self.cols=list(map(int,hyp_batch(base_raw@self.O2.T//2))) if cols is None else cols
        rlist=self.cols
        assert not np.any(raw@self.O2.T%2)
        transformed=raw@self.O2.T//2
        self.rnew=hyp_batch(transformed);self.ix=np.array([lkup[int(r)] for r in self.rnew],dtype=np.int64)
        req(np.array_equal(self.O2.T@self.O2,4*I),'Clifford_orthogonality')
        req(len(set(self.ix))==98280 and np.all(np.all(transformed==raw[self.ix],axis=1)|np.all(transformed==-raw[self.ix],axis=1)),'Clifford_short_lines',98280)
        req(not np.any((self.O2@BN)%2),'Clifford_raw_integrality')
        C=sp.Matrix(BN.tolist()).inv()*sp.Matrix(((self.O2@BN)//2).tolist())
        req(all(v.q==1 for v in C) and abs(C.det())==1,'Clifford_lattice_automorphism')
        req(self.cols==list(map(int,hyp_batch(base_raw@self.O2.T//2))) and len(ind(self.cols))==24,'Clifford_quotient_full_rank')
        req(all(not par((r>>12)&(r&MASK)) for r in self.cols),'Clifford_quotient_quadratic_basis',24)
        req(all(par(((r>>12)&(s&MASK))^((s>>12)&(r&MASK)))==int(i//12!=j//12 and i%12==j%12) for i,r in enumerate(self.cols) for j,s in enumerate(self.cols)),'Clifford_quotient_polar_basis',576)
        rl=np.zeros(len(RR),dtype=np.int64);sg=np.zeros(len(RR),dtype=np.int64)
        for j,r in enumerate(rlist):
            sel=(RR>>j)&1;sg^=sel*(pc[(rl>>12)&(r&MASK)]^((phases>>j)&1));rl^=sel*r
        assert np.array_equal(rl,self.rnew);self.sign=1-2*sg
        def pauli(v,r,s=0):return v[S^(r&MASK)]*(1-2*(pc[(r>>12)&(S^(r&MASK))]^s))
        if origin is None:
            for j in range(M):
                v=np.zeros(M,dtype=np.int64);v[j]=1
                for k,r in enumerate(rlist[12:]):
                    v=v+pauli(v,r,(phases>>(k+12))&1)
                    if not np.any(v):break
                    v//=abs(int(np.gcd.reduce(v)))
                if np.any(v):break
            origin=v;denom=int(np.sqrt(v@v));assert denom**2==v@v
        self.den=denom;origin=np.array(origin,dtype=np.int64)
        support=np.flatnonzero(origin); rr=np.empty((M,len(support)),dtype=np.int64); vv=rr.copy();rr[0]=support;vv[0]=origin[support]
        for j in range(1,M):
            b=j&-j;k=b.bit_length()-1;r=rlist[k];rr[j]=rr[j^b]^(r&MASK);vv[j]=vv[j^b]*(1-2*(pc[(r>>12)&rr[j^b]]^((phases>>k)&1)))
        self.spin=csr_matrix((vv.ravel(),(rr.ravel(),np.repeat(S,len(support)))),shape=(M,M));self.spinT=self.spin.T.tocsr()
        self.origin=origin.tolist(); self.phases=phases
        # Complete exact sparse intertwining and norm tests for all 24 generators.
        gram=self.spinT@self.spin
        req(gram.nnz==M and np.all(gram.diagonal()==denom**2),'Clifford_spin_orthogonality',M)
        for j,r in enumerate(rlist):
            dest=S^(r&MASK); phase=1-2*(pc[(r>>12)&dest]^((phases>>j)&1))
            lhs=self.spin[dest,:].multiply(phase[:,None]).tocsr()
            rhs=self.spin[:,S^(1<<j)] if j<12 else self.spin.multiply((1-2*((S>>(j-12))&1))[None,:]).tocsr()
            diff=lhs-rhs;diff.eliminate_zeros()
            req(diff.nnz==0,'Clifford_intertwining_columns',M)
        mu=np.zeros((300,300),dtype=np.int64)
        for k,(i,j) in enumerate(Ukeys):
            a=np.outer(self.O2[:,i],self.O2[:,j]);
            if i!=j:a=a+a.T
            mu[:,k]=[a[x,y] for x,y in Ukeys]
        self.mu=mu;self.mui=(mu.T*metric[:300][None,:])//metric[:300,None]
    def op(self,x,inv=False):
        sc=4*self.den
        y=np.empty_like(x);y[:300]=(self.mui if inv else self.mu)@x[:300]*self.den
        if inv:y[V0:W0]=self.sign*x[V0+self.ix]*sc
        else:y[V0+self.ix]=self.sign*x[V0:W0]*sc
        w=x[W0:].reshape(M,N);t=(self.spinT if inv else self.spin)@w@(self.O2 if inv else self.O2.T);y[W0:]=t.ravel()*2
        return y,sc
xi_data=cp['additional']['nonmonomial_generator']; xi=Clifford(xi_data['O2'],xi_data['quotient_columns'],xi_data['spin_origin_vector'],xi_data['spin_denominator'])
print('xi built',flush=True)
def norm(y,d):
    g=int(np.gcd(abs(d),np.gcd.reduce(y)));return y//g,d//g
def op(x,d,a):
    req(int(np.max(np.abs(x)))<2**50 and 0<d<2**50,'primitive_integer_safe_bounds')
    if a=='t':return norm(tau8@x,d*8)
    if a=='T':return norm(taui8@x,d*8)
    if a in 'xX':
        y,c=xi.op(x,a=='X');return norm(y,d*c)
    raise ValueError(a)
def invword(w):return w[::-1].swapcase()
def act(x,w):
    d=1
    for a in reversed(w):x,d=op(x,d,a)
    return x,d
def e(i):
    x=np.zeros(DIM,dtype=np.int64);x[i]=1;return x
# 1. Locate a conjugate of classical triality in the involution centralizer.
# The diagonal Qx action is sufficient to test the relevant involution transport
# on every nonzero coefficient of the full tau matrix.
def pauli_diag(r,s):
    assert r&MASK==0
    out=np.ones(DIM,dtype=np.int64)
    out[V0:W0]=1-2*pc[(r>>12)&(RR&MASK)]
    out[W0:]=np.repeat(1-2*(pc[(r>>12)&S]^s),N)
    return out
x=pauli_diag(0,1);z=pauli_diag(*Xom);y=x*z
T=tau8.tocoo()
for u,v in ((x,y),(y,z),(z,x)):
    req(np.all(v[T.row]==u[T.col]),'tau_four_group_action',T.nnz)
r=apply(xi.cols,Xom[0]);req(r&MASK==0,'xi_z_image_diagonal')
co=xi.spin.tocoo();xi_z_sign=pc[(Xom[0]>>12)&co.col]^pc[(r>>12)&co.row]
req(np.all(xi_z_sign==0),'xi_z_image_actual_sign',co.nnz)
rdiag=pauli_diag(r,0);req(np.all(rdiag[T.row]==rdiag[T.col]),'xi_z_image_commutes_tau',T.nnz)
bad=pauli_diag(r,1);req(not np.all(bad[T.row]==bad[T.col]),'wrong_central_sign_rejected')
negative_index=int(T.row[np.flatnonzero(bad[T.row]!=bad[T.col])[0]])
negative_col=int(T.col[np.flatnonzero(bad[T.row]!=bad[T.col])[0]])
# Also retain the wrong inverse ordering as a concrete negative control.
wrong_word='txtXT';wrong_witness=None
for i in range(1,24):
    q0,dd=act(e(Ui[0,i]),wrong_word);outside=np.flatnonzero(q0[300:])+300
    if len(outside):
        wrong_witness={'basis_index':Ui[0,i],'non_U_index':int(outside[0]),'numerator':int(q0[outside[0]]),'denominator':dd};break
req(wrong_witness is not None,'wrong_word_leaks_U')
# h0 = tau xi^-1; h0^-1 x h0 = xi z xi^-1 is fixed by tau.
# h0 tau h0^-1 is therefore in Gx0. Its U action must be orthogonal
# conjugation; recover the entire 24x24 matrix without assuming which one.
h0='tX';word=h0+'t'+invword(h0)
O=np.zeros((24,24),dtype=np.int64)
for i in range(N):
    v,dd=act(e(i),word);req(not np.any(v[300:]),'h0_tau_h0_inverse_diagonal_in_U')
    a=np.zeros((N,N),dtype=np.int64);req(not np.any(4*v[:300]%dd),'rank_one_integer_lift')
    for k,(j,l) in enumerate(Ukeys):a[j,l]=a[l,j]=v[k]*4//dd
    j=int(np.flatnonzero(a.diagonal())[0]);O[:,i]=a[:,j]
    req(np.array_equal(np.outer(O[:,i],O[:,i]),a),'rank_one_frame_reconstruction')
for i in range(1,N):
    v,dd=act(e(Ui[0,i]),word);req(not np.any(v[300:]),'h0_tau_h0_inverse_offdiag_in_U')
    a=np.outer(O[:,0],O[:,i]);a=a+a.T;target=np.array([a[j,k] for j,k in Ukeys])
    if np.array_equal(4*v[:300],-dd*target):O[:,i]*=-1
    else:req(np.array_equal(4*v[:300],dd*target),'relative_column_sign')
req(np.array_equal(O.T@O,4*I),'recovered_lattice_O_orthogonal')
if np.array_equal(O@O@O,-8*I):O=-O
req(np.array_equal(O@O@O,8*I) and np.array_equal(O,xi.O2.T),'recovered_lattice_O_equals_xi_inverse')
# Explicit direct comparison on all 300 U columns (not just the extraction inputs).
for k,(i,j) in enumerate(Ukeys):
    v,dd=act(e(k),word);a=np.outer(O[:,i],O[:,j]);a=a if i==j else a+a.T
    target=np.array([a[l,m] for l,m in Ukeys]);req(not np.any(v[300:]) and np.array_equal(4*v[:300],dd*target),'conjugated_tau_U_all_columns')
print('centralizer reduction and all 300 U columns verified',flush=True)
SC2=list(map(int,hyp_batch(base_raw@O.T//2)))
fixed=[]
for ix in combinations(range(N),4):
    for neg in (0,1):
        v=np.zeros(N,dtype=np.int64);v[list(ix)]=4
        if neg:v[ix[0]]=-4
        r1=hyp(v)
        if apply(SC2,r1)==r1:fixed.append((mask(ix),neg,r1))
req(len(fixed)==270,'fixed_tetrad_representative_count');req(len({r for _,_,r in fixed})==45,'distinct_fixed_tetrad_classes');print('distinct fixed tetrad classes',45,flush=True)
# Candidate Leech frame change: a genuine sextet, with the source's top-row
# condition. O preserves the selected norm-eight quotient class.
selected=None
for tet,neg,r1 in fixed:
    sextet=[tet]+sorted(o^tet for o in octads if o&tet==tet)
    req(len(sextet)==6 and sum(sextet)==ALL and all(a|b in G and not a&b for a,b in combinations(sextet,2)),'candidate_sextet_valid')
    top=next(mask(q) for q in product(*[list(bits(t)) for t in sextet]) if all((mask(q)^t) in G for t in sextet))
    A=np.zeros((N,N),dtype=np.int64)
    for v in sextet:
        ix=list(bits(v));a=2*np.eye(4,dtype=np.int64)-np.ones((4,4),dtype=np.int64);row=next(j for j,i in enumerate(ix) if top>>i&1);a[row]*=-1;A[np.ix_(ix,ix)]=a
    for i,B0 in enumerate((A,A.T)):
        if hyp(4*B0[:,0])!=r1:continue
        mat=B0.T@O@B0
        if np.any(mat%8):continue
        P=mat//8
        if np.array_equal(P.T@P,I) and np.array_equal(P@P@P,I):
            selected={'tetrad':tet,'negative_entry':neg,'quotient_class':r1,'sextet':sextet,'top_row':top,'inverse_frame':bool(i)};A=B0.copy();break
    if selected is not None:break
req(selected is not None,'fixed_cross_to_monomial')
# 2. Remove the monomial signs using a Golay sign change, align coordinate
# permutations via exact M24 stabilizer chains.
p=tuple(map(int,np.argmax(abs(P),axis=0)))
s=mask(i for i in range(N) if P[i,np.argmax(abs(P[i]))]<0)
req(s in G and {pm(w,p) for w in G}==G,'monomial_code_and_sign_preservation',M)
w=pm(s,p);req(w^pm(w,p)==s and w in G,'monomial_sign_correction')
D=np.diag(1-2*vp(w));req(np.array_equal(D@P@D,I[:,p]),'sign_correction_exact')
G24=PermutationGroup([Permutation(list(q)) for q in gens]+[Permutation(cp['M24_extension']['selected']['permutation'])]);req(G24.order()==244823040,'M24_exact_order')
g=next(tuple(r['permutation']) for r in cp['mixed_census'] if r['base_character']==782)
t,f0=sec[g];f0=f0^(f0^f0[t]^f0[t[t]]);req(not np.any(f0^f0[t]^f0[t[t]]) and np.array_equal(t[t[t]],S),'retained_g_order3_spin')
fixp=[i for i in range(N) if p[i]==i];fixg=[i for i in range(N) if g[i]==i];req(len(fixp)==len(fixg)==6,'six_fixed_coordinate_labels')
pg=Permutation(list(p));gg=Permutation(list(g));m=None;tries=0
for dest in permutations(fixg,5):
    H=G24;a=Permutation(list(range(N)))
    for i,j in zip(fixp[:5],dest):
        trans=next((u for u in H.orbit_transversal(a(i)) if u(a(i))==j),None)
        if trans is None:break
        a=a*trans;H=H.stabilizer(j)
    else:
        for b in H.generate_schreier_sims():
            c=a*b;tries+=1
            if ~c*pg*c==gg:m=c;break
    if m is not None:break
req(m is not None and {pm(w,tuple(m.array_form)) for w in G}==G,'explicit_M24_conjugator',M)
M0=I[:,m.array_form];C2=2*M0@D
req(np.array_equal(M0@D@P@D@M0.T,I[:,g]),'complete_lattice_conjugacy')
B1=Clifford(A);B2=Clifford(C2)
# Actual retained g, including its phase, not an arbitrary same-class lift.
qg=np.empty(DIM,dtype=np.int64);sg=np.ones(DIM,dtype=np.int64)
for (i,j),k in Ui.items():qg[k]=Ui[tuple(sorted((g[i],g[j])))]
rr=hyp_batch(raw[:,np.argsort(g)]);qg[V0:W0]=[vid(int(r)) for r in rr];sg[V0:W0]=1-2*f0[RR&MASK].astype(np.int64);qg[W0:]=(W0+N*t[:,None]+np.array(g)[None,:]).ravel();sg[W0:]=np.repeat(1-2*f0.astype(np.int64),N)
req(np.array_equal(qg[qg[qg]],np.arange(DIM)) and np.all(sg*sg[qg]*sg[qg[qg]]==1),'g_full_order3',DIM)
req(int(sg[qg==np.arange(DIM)].sum())==783,'g_full_character')
# All exact word applications below are bounded; every primitive step has
# integer row-l1 norm <= 4096 (actual maximum is smaller). The check makes
# int64 overflow impossible in both the sparse actions and their intermediates.
max_abs=0;max_den=0
# Pauli correction will be set after extracting the residual.
Qlabel=0

def run(v,word):
    global max_abs,max_den
    dd=1
    for a in reversed(word):
        amax=int(np.max(np.abs(v)));max_abs=max(max_abs,amax);max_den=max(max_den,dd)
        req(amax<2**50 and dd<2**50,'integer_safe_action_bounds')
        if a in 'abAB':
            y,c=(B1 if a in 'aA' else B2).op(v,a.isupper());v,dd=norm(y,dd*c)
        elif a=='g':
            y=np.empty_like(v);y[qg]=sg*v;v=y
        elif a=='G':v=sg*v[qg]
        elif a in 'qQ':
            q=Qlabel;vv=v.copy();vv[V0:W0]*=1-2*(pc[(q>>12)&(RR&MASK)]^pc[(RR>>12)&(q&MASK)])
            out=v[W0:].reshape(M,N)*(1-2*pc[(q>>12)&S])[:,None];vv[W0:]=out[S^(q&MASK)].ravel()
            if a=='Q' and par((q>>12)&(q&MASK)):vv[W0:]*=-1
            v=vv
        else:v,dd=op(v,dd,a)
    return v,dd
h='bAtX';v=h+'t'+invword(h);u=v+'G'
# This difference lies in Qx, because the U action agrees exactly. Extract
# its signed Pauli label on thirteen spin basis states.
for i in (0,24,85,299):
    y,dd=run(e(i),u);req(dd==1 and np.array_equal(y,e(i)),'residual_U_witness')
y,dd=run(e(W0),u);nz=np.flatnonzero(y);req(len(nz)==1 and dd==1 and (nz[0]-W0)%24==0,'residual_spin_origin')
r0=int((nz[0]-W0)//24);s0=int(y[nz[0]]<0);r1=0
for j in range(12):
    y,dd=run(e(W0+24*(1<<j)),u);nz=np.flatnonzero(y);req(len(nz)==1 and dd==1 and nz[0]==W0+24*(r0^(1<<j)),'residual_spin_basis')
    r1|=(int(y[nz[0]]<0)^s0)<<j
r=r0+(r1<<12)
# 3. Solve the quotient coboundary (I+S_g)q=r and check its full central sign.
cols=list(map(int,hyp_batch(base_raw[:,np.argsort(g)])))
def gpauli(a):
    R,ss=a;u=R&MASK;v0=apply(cols,R);req(t[u]==(v0&MASK),'g_Pauli_quotient')
    return v0,ss^int(f0[u])
def pinv(a):return a[0],a[1]^par((a[0]>>12)&(a[0]&MASK))
basis={}
for j in range(24):
    u=(1<<j)^cols[j];k=1<<j
    while u:
        b=u.bit_length()-1
        if b in basis:u^=basis[b][0];k^=basis[b][1]
        else:basis[b]=(u,k);break
u=r;k=0
while u:
    b=u.bit_length()-1;req(b in basis,'residual_in_image');u^=basis[b][0];k^=basis[b][1]
q=(k,0);req(mul(q,gpauli(pinv(q)))==(r,s0),'central_sign_corrected_exactly');Qlabel=k
final='Q'+h;conj=final+'t'+invword(final)
print('conjugator',final,'residual',r,s0,'Pauli correction',k,'rank',len(basis),flush=True)
# 4. Exact verification on a generating set for the entire real Griess
# algebra, not a probabilistic trace match. Reconstruct the arc graph.
faces=list(product(range(3),(1,-1)))
def xyz(v):return np.array([1-2*(v>>j&1) for j in range(3)],dtype=np.int64)
fv={f:{v for v in range(8) if xyz(v)[f[0]]==f[1]} for f in faces};arc={}
for f,g0 in product(faces,repeat=2):
    if f[0]==g0[0]:continue
    a,b=sorted(fv[f]&fv[g0])
    if int(np.cross(xyz(a),xyz(b))[g0[0]])*g0[1]<0:a,b=b,a
    arc[8*g0[0]+a]=(a,b)
ED=sorted({tuple(sorted((i,j))) for i,j in combinations(range(24),2) if arc[i][0]==arc[j][0] or arc[i]==arc[j][::-1]})
req(len(ED)==36,'local_graph_36_edges')
req(ED==[tuple(v) for v in json.loads((ROOT/'monster_selection_results.json').read_text())['locality']['graph_edges']],'retained_local_graph')
# Graph connectivity and triangles, the conditions used in CP04 generation.
reach={0}
while True:
    new=reach|{j for i,j in ED if i in reach}|{i for i,j in ED if j in reach}
    if new==reach:break
    reach=new
req(len(reach)==24 and any((i,j) in ED and (i,k) in ED and (j,k) in ED for i,j,k in combinations(range(24),3)),'connected_graph_with_triangle')
req(all(int(r)&MASK==0 for r in RR[:552]) and len(ind([int(r)>>12 for r in RR[:552]]))==12,'pair_characters_span_all_spin_directions')
# The CP04 three-family identities generate U+V_I, then CP05 character
# projectors and Fourier inversion generate W and V in any such gauge.
# Check all 72 local generators and the uniform tensor seed. Each side is
# compared exactly in every output coordinate, including the zero entries.
test_inputs=[]
for i,j in ED:
    v=e(Ui[i,j]);test_inputs.append((f'A_{i}_{j}',v))
    v=e(vid(xdelt((1<<i)^(1<<j))[0]));v[vid(mul(Xom,xdelt((1<<i)^(1<<j)))[0])]=-1;test_inputs.append((f'B_{i}_{j}',v))
v=np.zeros(DIM,dtype=np.int64);v[W0::24]=1;test_inputs.append(('uniform_tensor_seed',v))
verification=[]
for name,v in test_inputs:
    left,dd=run(v.copy(),conj);right,ee=run(v.copy(),'g');req(np.array_equal(ee*left,dd*right),'conjugacy_generating_set_full_coordinates',DIM)
    # independent reverse action on same test inputs
    l2,d2=run(v.copy(),invword(final)+'g'+final);r2,e2=run(v.copy(),'t');req(np.array_equal(e2*l2,d2*r2),'reverse_conjugacy_generating_set_full_coordinates',DIM)
    verification.append({'input':name,'input_support':int(np.count_nonzero(v)),'output_support':int(np.count_nonzero(right)),'left_denominator':dd,'reverse_denominator':d2,'output_sha256':sha256(np.asarray(right,dtype='<i8').tobytes()).hexdigest()})
print('73 generators verified both directions',flush=True)
# 5. The physical six ports are not a genuine Golay sextet. This is a
# specific obstruction to using the CP10 half-Hadamard frame change locally.
ports=[mask(8*j+v for v in range(8) if v>>j&1==b) for b,j in product(range(2),range(3))]
valid_pairs=[(i,j) for i,j in combinations(range(6),2) if ports[i]|ports[j] in G];invalid_pairs=[(i,j) for i,j in combinations(range(6),2) if ports[i]|ports[j] not in G]
req(valid_pairs==[(0,3),(1,4),(2,5)],'physical_port_union_octads')
sextets=set()
for ix in combinations(range(N),4):
    tet=mask(ix);ss=tuple(sorted([tet]+[o^tet for o in octads if o&tet==tet]));req(len(ss)==6 and sum(ss)==ALL and all(a|b in G and not a&b for a,b in combinations(ss,2)),'all_tetrad_sextets');sextets.add(ss)
req(len(sextets)==1771,'sextet_census')
overlap=Counter(len(set(ss)&set(ports)) for ss in sextets);req(overlap=={0:1768,2:3},'physical_port_overlap_census')
# Exact minimal reallocation of port memberships: for each genuine sextet,
# exhaust all 6! ways of matching its blocks to the original labelled ports.
# Each coordinate remaining in its port contributes one to the score.
perm6=np.array(list(permutations(range(6))),dtype=np.int64)
score_hist=Counter();nearest=[];best_score=-1
for ss in sorted(sextets):
    counts=np.array([[(a&b).bit_count() for b in ss] for a in ports],dtype=np.int64)
    scores=counts[np.arange(6)[None,:],perm6].sum(axis=1)
    score=int(scores.max());score_hist[score]+=1
    if score>best_score:best_score=score;nearest=[]
    if score==best_score:
        for pmatch in perm6[scores==score]:
            dest=[ss[i] for i in pmatch];moved=[i for i in range(N) if next(j for j,v in enumerate(ports) if v>>i&1)!=next(j for j,v in enumerate(dest) if v>>i&1)]
            req(len(moved)==N-score,'nearest_sextet_move_witness')
            nearest.append({'sextet':ss,'matched_blocks':dest,'moved_labels':moved})
req(best_score==18 and len({tuple(v['sextet']) for v in nearest})==4,'minimum_port_reallocation')
selected_scores={}
for name,ss in [('CP10',xi_data['sextet']),('CP11',selected['sextet'])]:
    counts=np.array([[(a&b).bit_count() for b in ss] for a in ports],dtype=np.int64)
    selected_scores[name]=int(counts[np.arange(6)[None,:],perm6].sum(axis=1).max())
req(selected_scores=={'CP10':8,'CP11':8},'selected_frames_not_minimum_reallocation')
print('minimum reassigned labels',24-best_score,'nearest sextets',len({tuple(v['sextet']) for v in nearest}),flush=True)
# Witness for ANY blockwise flat 4x4 signed Hadamard operation: the short
# vector 4(e_i+e_j) for different ports maps to raw ±2 on exactly their
# union. If not a Golay octad, the mod-four lattice condition is impossible.
witness_ports=invalid_pairs[0];ii=next(bits(ports[witness_ports[0]]));jj=next(bits(ports[witness_ports[1]]));req(hyp(4*(I[ii]+I[jj])) in lkup,'short_line_input_for_port_obstruction')
# Independent concrete test using standard Hadamard on the physical ports.
H4=2*np.eye(4,dtype=np.int64)-np.ones((4,4),dtype=np.int64);Olocal=np.zeros((N,N),dtype=np.int64)
for pmask in ports:
    ix=list(bits(pmask));Olocal[np.ix_(ix,ix)]=H4
badvec=Olocal@(4*(I[ii]+I[jj]))//2;req(mask(np.flatnonzero(badvec))==ports[witness_ports[0]]|ports[witness_ports[1]] and set(abs(badvec))=={0,2},'local_Hadamard_non_Golay_support')
assert set(map(int,np.unique(badvec)))<={-2,0,2}
# Output a complete deterministic certificate of the conjugator, including
# all new spin origins and generator-image signs, and the retained g action.
def cliff_record(c):return {'O2':c.O2.tolist(),'quotient_columns':c.cols,'spin_origin':c.origin,'spin_denominator':c.den,'generator_phase_mask':c.phases,'short_line_sign_sha256':sha256(np.asarray(c.sign,dtype='<i8').tobytes()).hexdigest()}
result={'scope':'Exact conjugator for the specified CP10 internal scalar g and classical triality, conditional on the classical Griess algebra and automorphism construction. Not an explanation of Monster necessity.',
'input_CP10_script_sha256':sha256(src.encode()).hexdigest(),'input_Golay_sha256':Ghash,
'centralizer_reduction':{'xi_z_image':apply(xi.cols,Xom[0]),'xi_z_image_sign':0,'negative_wrong_sign_matrix_entry':[negative_index,negative_col],'negative_wrong_order':wrong_witness,'h0':'tX','conjugated_tau_lattice_O2':O.tolist(),'fixed_tetrad_representatives':[list(x) for x in fixed],'distinct_fixed_tetrad_classes':len({r for _,_,r in fixed})},
'frame_change':selected,'monomial_intermediate':{'permutation':p,'negative_mask':s,'Golay_sign_correction':w,'M24_conjugating_permutation':m.array_form,'stabilizer_candidates_tried':tries},
'operators':{'a':cliff_record(B1),'b':cliff_record(B2),'x':cliff_record(xi),'g':{'permutation':g,'spin_index_permutation':t.tolist(),'phase_bits':f0.tolist(),'trace':783},'q':{'label':Qlabel,'central_sign':0}},
'conjugator':{'word':final,'inverse_word':invword(final),'equality':'c tau c^-1 = g','notation':'t=tau,x=CP10 xi,a=new sextet Clifford,b=monomial Clifford,q=Pauli; uppercase=inverse; rightmost first','residual_Pauli_label':r,'residual_central_sign':s0,'coboundary_rank':len(basis),'correction_label':Qlabel,'conjugacy_word':conj,'verified_generating_inputs':verification,'generator_count':len(test_inputs),'max_input_numerator_during_checked_word':max_abs,'max_denominator_during_checked_word':max_den},
'port_obstruction':{'port_masks':ports,'valid_octad_unions':valid_pairs,'invalid_octad_unions':invalid_pairs,'sextet_count':len(sextets),'sextet_shared_port_histogram':dict(overlap),'max_retained_coordinate_histogram':dict(score_hist),'minimum_reassigned_labels':24-best_score,'matching_candidates_examined':len(sextets)*len(perm6),'nearest_sextets':nearest,'selected_max_retained':selected_scores,'witness_input_coordinate_pair':[ii,jj],'witness_output':badvec.tolist(),'selected_sextets':{'CP10':xi_data['sextet'],'CP11':selected['sextet']},'scope':'No blockwise flat 4x4 Hadamard on the unchanged physical ports preserves the Leech lattice; not a general impossibility of native geometric lifts.'},'checks':dict(checks)}
(ROOT/'monster_conjugacy_results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('SUCCESS',final,'rank',len(basis),'tries',tries,'fixed crosses',len(fixed),'overlap',overlap,'max abs',max_abs,'max den',max_den,'checks',dict(checks),flush=True)
