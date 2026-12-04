"""CP17: explicit phase subgroup of the registered full Griess algebra.
Uses exact signed permutations, sparse integer arithmetic and binary elimination.
"""
import sys, time, json, hashlib, math
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from functools import reduce
from operator import xor
import numpy as np
from scipy.sparse import csr_matrix, csc_matrix, kron
ROOT=Path(__file__).resolve().parent
import monster_frame_order_experiment as cp
N=24; M=4096; MASK=M-1; DIM=196884; V0=300; W0=98580
checks=Counter()
def req(x,k,n=1):
    if not x:raise AssertionError(k)
    checks[k]+=int(n)
def par(x):return int(x).bit_count()&1
def app(cols,w):return cp.apply(cols,int(w))
def ind(xs):return cp.ind(xs)
def sha(f):return hashlib.sha256((ROOT/f).read_bytes()).hexdigest()
def digest(a):return hashlib.sha256(np.asarray(a,dtype='<i8').tobytes()).hexdigest()
old=json.loads((ROOT/'monster_shimakura_results.json').read_text()); prior15=json.loads((ROOT/'monster_frame_order_results.json').read_text())
req(hashlib.sha256(cp.GEN.astype('<i2').tobytes()).hexdigest()==prior15['generator_sha256'],'CP15_generator_identity')
for f,h in old['inputs'].items():req(sha(f)==h,'CP16_input_identity')
L=ind([int(cp.RR[i]) for ix in cp.locsets for i in ix]);req(len(L)==12,'local_root_span_rank')
req(all(not par((a>>12)&(a&MASK)) for a in L) and all(not cp.hp(a,b) for a,b in combinations(L,2)),'singular_Lagrangian',78)
# Use the retained CP10 definitions with the expensive unrelated tests and
# later file-writing code omitted, and explicitly verify source dictionary.
src=(ROOT/'monster_triality_experiment.py').read_text(); a=src.index('for a in range(M):\n    dz=WW[a]'); b=src.index('raw=[]',a); c=src.index('for i,col in mono.items():',b)
ns={'__file__':str(ROOT/'monster_triality_experiment.py')};exec(src[:a]+src[b:c],ns)
req(np.array_equal(cp.RR,ns['RR']) and np.array_equal(cp.raw,ns['raw']),'CP10_CP15_lattice_registration',98280)
req(ns['GB']==cp.cp10['code_basis'] and ns['Xd']==list(map(tuple,cp.cp10['source_xd_signed_labels'])) and ns['Xi']==list(map(tuple,cp.cp10['source_xi_signed_labels'])),'CP10_source_dictionary')
mono=ns['mono'];blocks=ns['blocks'];Ui=ns['Ui'];metric=np.ones(DIM,dtype=np.int64);metric[24:300]=2
rr=[];cc=[];vv=[]
for i,col in mono.items():
    for j,v in col:rr.append(j);cc.append(i);vv.append(v)
rr=np.concatenate([np.array(rr)]+[np.repeat(ids,64) for _,ids,_,_ in blocks]);cc=np.concatenate([np.array(cc)]+[np.tile(ids,64) for _,ids,_,_ in blocks]);vv=np.concatenate([np.array(vv)]+[m.ravel() for _,_,m,_ in blocks]);tau8=csr_matrix((vv,(rr,cc)),shape=(DIM,DIM));del rr,cc,vv
tr=tau8.T.tocoo();req(not np.any((tr.data*metric[tr.col])%metric[tr.row]),'triality_inverse_integral');taui8=csr_matrix((tr.data*metric[tr.col]//metric[tr.row],(tr.row,tr.col)),shape=(DIM,DIM));del tr
# Verify tau and inverse exactly in its disjoint blocks (CP10 proof also retained).
parts=[];done=set()
for i,col in mono.items():
    if i in done:continue
    orbit={i}; todo=[i]
    for j in todo:
        for k,_ in mono[j]:
            if k not in orbit:orbit.add(k);todo.append(k)
    done.update(orbit);parts.append(sorted(orbit))
parts += [list(ids) for _,ids,_,_ in blocks]
req(sum(map(len,parts))==DIM and len(set(x for p in parts for x in p))==DIM,'triality_block_partition')
for ids in parts:
    if len(ids)==1:mat=np.array([[mono[ids[0]][0][1]]])
    elif len(ids)<=3:mat=np.array([[dict(mono[j]).get(i,0) for j in ids] for i in ids])
    else:continue # 64 blocks checked exactly in executed CP10 prefix
    req(np.array_equal(mat@mat@mat,512*np.eye(len(ids),dtype=np.int64)) and np.array_equal(mat.T@(metric[ids,None]*mat),64*np.diag(metric[ids])),'small_triality_order_metric')
print('triality reconstructed',tau8.nnz,flush=True)
idx=np.arange(DIM,dtype=np.int64);S=np.arange(M,dtype=np.int64);pc=np.array([par(i) for i in range(M)],dtype=np.int64)
def pauli(r,s=0):
    dest=idx.copy();sign=np.ones(DIM,dtype=np.int64);sign[V0:W0]=1-2*(pc[((cp.RR>>12)&(r&MASK))]^pc[(cp.RR&MASK)&(r>>12)]);dest[W0:]=W0+(((S^(r&MASK))[:,None])*24+np.arange(24)).ravel();sign[W0:]=np.repeat(1-2*(pc[S&(r>>12)]^s),24);return dest,sign
def smat(p,s):return csr_matrix((s,(p,idx)),shape=(DIM,DIM))
def conjugate(dest,sign):
    T=(tau8[:,dest].multiply(sign[None,:]).tocsr()@taui8).tocsc();T.eliminate_zeros();req(np.all(np.diff(T.indptr)==1) and np.all(abs(T.data)==64),'tau_conjugate_signed_monomial',DIM);return T.indices.astype(np.int64),T.data//64
P0=[pauli(r,s) for r,s in [(0,1)]+[(r,0) for r in L]]
P1=[conjugate(d,sg) for d,sg in P0];P=P0+P1
# Verify every proposed operator and pair on every basis coordinate.
for i,(p,s) in enumerate(P):
    req(np.array_equal(np.sort(p),idx) and np.array_equal(p[p],idx) and np.all(s*s[p]==1),'phase_involutions',DIM)
    req(np.array_equal(metric[p],metric),'phase_metric',DIM)
    for q,t in P[:i]:req(np.array_equal(p[q],q[p]) and np.array_equal(t*s[q],s*t[p]),'phase_pair_commutation',DIM)
# Exact local basis IDs in CP10's full coordinates.
local_ids=np.array(sorted([Ui[ij] for ij in cp.UK]+[V0+int(i) for ix in cp.locsets for i in ix]),dtype=np.int64)
req(len(local_ids)==468,'local_dimension')
for p,s in P:req(np.array_equal(p[local_ids],local_ids) and np.all(s[local_ids]==1),'fixes_local_pointwise',468)
print('26 candidates commute and fix local algebra',flush=True)
# Simultaneous character basis from orbits of the unsigned permutations.
# On each orbit use products of free generators to reach each basis vector.
# A dependent generator gives its character equation by comparing signs
# at the representative. Commutativity propagates that equation to the orbit.
vis=np.zeros(DIM,bool);orbits=[];allchars=Counter();orbit_hist=Counter()
for v in range(DIM):
    if vis[v]:continue
    orbit=[v];words=[0];sign=[1];lookup={v:0};constraints=[]
    for j,(p,s) in enumerate(P):
        w=int(p[v]);val=int(s[v]);
        if w in lookup:
            k=lookup[w];constraints.append((1<<j,words[k],int(val!=sign[k])))
        else:
            n=len(orbit);new=[int(p[u]) for u in orbit];assert not set(new)&lookup.keys();lookup.update((u,i+n) for i,u in enumerate(new));sign += [int(s[u])*t for u,t in zip(orbit,sign)];words += [x^(1<<j) for x in words];orbit+=new
    vis[orbit]=True;orbit_hist[len(orbit)]+=1
    chars=[]
    for t in words:
        char=t
        for j,k,z in constraints:
            if par(t&k)^z:char|=j
        chars.append(char)
    allchars.update(chars);orbits.append((orbit,words,sign,chars))
req(sum(allchars.values())==DIM and len(ind(allchars))==15,'joint_character_rank')
rows=ind(allchars);cols=[sum((r>>i&1)<<j for j,r in enumerate(rows)) for i in range(len(P))];cbase=ind(cols);sel=[cols.index(x) for x in cbase];req(len(sel)==15 and sel[:13]==list(range(13)),'independent_phase_basis')
def compact(c):return sum((c>>j&1)<<k for k,j in enumerate(sel))
# Explicit linear expression for every candidate in chosen generators.
char_rows=[compact(r) for r in rows];assert len(ind(char_rows))==15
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
expand=lin(char_rows,rows,15);relations=[sum((x>>j&1)<<i for i,x in enumerate(expand)) for j in range(26)]
for c in allchars:req(app(expand,compact(c))==c,'all_character_relations')
chosen=[P[i] for i in sel]
# Direct matrix check of the dependent relations, independent of character algorithm.
for i,word in enumerate(relations):
    p=idx.copy();s=np.ones(DIM,dtype=np.int64)
    for j in cp.bits(word):q,t=chosen[j];s*=t[p];p=q[p]
    req(np.array_equal(p,P[i][0]) and np.array_equal(s,P[i][1]),'dependent_phase_relation_full',DIM)
# Construct the exact unnormalized joint eigenbasis F. Its columns have
# disjoint orbit supports or orthogonal signs within each orbit.
fr=[];fc=[];fv=[];labels=[];rep_weights=[];basis_reps={};pos=0
weights=np.zeros((DIM,3),dtype=np.int64)
for (i,j),k in Ui.items():weights[k,i//8]+=2;weights[k,j//8]+=2
for j in range(3):weights[V0:W0,j]=np.sum(cp.raw[:,8*j:8*j+8]**2,axis=1)//8
weights[W0:]=1;weights[W0+np.arange(M*24),np.tile(np.arange(24)//8,M)]+=1
for orbit,words,sign,chars in orbits:
    n=len(orbit);sign=np.array(sign,dtype=np.int64); req(np.all(weights[orbit]==weights[orbit[0]]),'joint_idempotent_weight_preserved',n)
    for j,c in enumerate(chars):
        lab=compact(c);co=sign*np.array([(-1)**par(c&w) for w in words],dtype=np.int64)
        fr.extend(orbit);fc.extend([pos+j]*n);fv.extend(co.tolist());labels.append(lab);rep_weights.append(weights[orbit[0]].tolist());basis_reps.setdefault(lab,pos+j)
    pos+=n
F=csr_matrix((np.array(fv,dtype=np.int64),(fr,fc)),shape=(DIM,DIM));del fr,fc,fv
labels=np.array(labels,dtype=np.int64);rep_weights=np.array(rep_weights,dtype=np.int64);F2=F.T.tocsr();G=F2@F;req(G.nnz==DIM and np.all(G.diagonal()>0),'joint_basis_orthogonal',DIM)
for j,(p,s) in enumerate(chosen):
    A=smat(p,s)@F-F.multiply((1-2*((labels>>j)&1))[None,:]);A.eliminate_zeros();req(not A.nnz,'full_eigenbasis_check',DIM)
req(np.array_equal(np.sort(F[:,labels==0].nonzero()[0]),local_ids),'fixed_space_exactly_local',468)
mult=Counter(map(int,labels));req(Counter(mult.values())=={468:1,64:93,8:23808},'full_joint_multiplicity_census')
print('phase rank',len(sel),'selected',sel,'orbit sizes',orbit_hist,'joint dimensions',Counter(mult.values()),flush=True)
# Character trace over all 32768 group elements via exact Walsh transform.
walsh=np.bincount(labels,minlength=32768).astype(np.int64)
for k in range(15):
    ar=walsh.reshape(-1,2,1<<k);a=ar[:,0,:].copy();b=ar[:,1,:].copy();ar[:,0,:]=a+b;ar[:,1,:]=a-b
trhist=Counter(map(int,walsh[1:]-1));print('trace classes',trhist,flush=True)
# Map each retained full generator on the actual joint character spaces.
# Compute F^T A F in bounded column blocks, not a dense 196884^2 matrix.
# First use 15 independent witness eigenspaces to solve for the induced map.
charbasis=ind(sorted(basis_reps));witness=np.array([basis_reps[c] for c in charbasis]);req(len(charbasis)==15,'character_span_basis')
def map_action(A,name):
    T=F2@(A@F[:,witness]);T.eliminate_zeros();T=T.tocsc();outs=[]
    for j in range(15):
        lab=np.unique(labels[T.indices[T.indptr[j]:T.indptr[j+1]]]);req(len(lab)==1,'witness_image_single_grade');outs.append(int(lab[0]))
    ac=lin(charbasis,outs,15);req(len(ind(ac))==15,'induced_map_invertible');tab=np.array([app(ac,i) for i in range(32768)],dtype=np.int64)
    total=0
    step=DIM if A.nnz==DIM else 32768
    for start in range(0,DIM,step):
        stop=min(DIM,start+step);T=(F2@(A@F[:,start:stop])).tocoo();T.eliminate_zeros()
        req(np.array_equal(labels[T.row],tab[labels[start+T.col]]),'full_grade_covariance_nonzeros',T.nnz)
        req(len(np.unique(T.col))==stop-start,'no_zero_image_columns',stop-start);total+=T.nnz
    print('action',name,'nonzeros',total,flush=True);return ac,total
# Each of the four CP14 lifts is reconstructed from the saved signed
# generator images and spin-origin numerator. Same sign convention as CP15.
def nearest(j):
    item=cp.cp14['lifts'][j];O=np.asarray(item['O2'],dtype=np.int64);phi=list(map(tuple,item['order3_signed_generator_images']));v=np.array(item['spin_origin_numerator'],dtype=np.int64);den=item['spin_denominator'];supp=np.flatnonzero(v)
    rr=np.empty((M,len(supp)),dtype=np.int64);vv=rr.copy();rr[0]=supp;vv[0]=v[supp]
    for t in range(1,M):
        b=t&-t;r,s=phi[b.bit_length()-1];rr[t]=rr[t^b]^(r&MASK);vv[t]=vv[t^b]*(1-2*(pc[(r>>12)&rr[t^b]]^s))
    T=csr_matrix((vv.ravel(),(rr.ravel(),np.repeat(S,len(supp)))),shape=(M,M));T.eliminate_zeros();gram=T.T@T;req(gram.nnz==M and np.all(gram.diagonal()==den**2),'nearest_spin_gram',M)
    for k,(r,s) in enumerate(phi):
        dest=S^(r&MASK);phase=1-2*(pc[(r>>12)&dest]^s);lhs=T[dest,:].multiply(phase[:,None]);rhs=T[:,S^(1<<k)] if k<12 else T.multiply((1-2*((S>>(k-12))&1))[None,:]);diff=lhs-rhs;diff.eliminate_zeros();req(not diff.nnz,'nearest_spin_intertwine',M)
    mu=np.zeros((300,300),dtype=np.int64);keys=list(sorted(Ui,key=Ui.get))
    for k,(a,b) in enumerate(keys):
        mat=np.outer(O[:,a],O[:,b]);mat=mat if a==b else mat+mat.T;mu[:,k]=[mat[x,y] for x,y in keys]
    r,sg=cp.signs_for(phi,cp.RR);ix=np.array([cp.lookup[int(x)] for x in r]);sc=4*den
    req(np.all((cp.raw@O.T)%2==0),'nearest_raw_divisible');rawnew=(cp.raw@O.T)//2;req(np.all(np.all(rawnew==cp.raw[ix],axis=1)|np.all(rawnew==-cp.raw[ix],axis=1)),'nearest_full_line_registration',98280)
    from scipy.sparse import block_diag
    V=csr_matrix((sg*sc,(ix,np.arange(len(ix)))),shape=(len(ix),len(ix)))
    return block_diag((csr_matrix(mu*den),V,kron(T,csr_matrix(O),format='csr')*2),format='csr')
# CP09 original coordinate lifts. Sign on X_r follows the signed Pauli
# automorphism, and is independently compared with the quadratic spin rule.
def coord(j):
    g=np.array(cp.cp9['lift_group_generators'][j]);it=cp.cp9['extraspecial_lifts'][j];t=np.array([app(it['spin_permutation_columns'],i) for i in range(M)]);f=np.zeros(M,dtype=np.int64)
    for u,v in it['spin_quadratic_pairs']:f^=(S>>u)&(S>>v)&1
    p=idx.copy();sg=np.ones(DIM,dtype=np.int64)
    for (a,b),k in Ui.items():p[k]=Ui[tuple(sorted((int(g[a]),int(g[b]))))]
    r,s=cp.signs_for(list((int(x),0) for x in it['quotient_columns']),cp.RR);p[V0:W0]=[V0+cp.lookup[int(x)] for x in r];sg[V0:W0]=s
    req(np.array_equal(s,1-2*f[cp.RR&MASK]),'coordinate_phase_dictionary',98280)
    p[W0:]=(W0+24*t[:,None]+g[None,:]).ravel();sg[W0:]=np.repeat(1-2*f,24)
    return smat(p,sg)
# For each matrix, also check actual restriction against CP15 permutation
# on all 1488 axis vectors. The basis conversion is exact up to global scale.
def verify_restriction(A,j):
    ordered=np.array([Ui[ij] for ij in cp.UK]+[V0+int(i) for ix in cp.locsets for i in ix]);out=A[:,ordered];req(set(out.nonzero()[0]).issubset(set(ordered)),'full_action_preserves_local')
    B=out[ordered,:];X=B@cp.AX.T;Y=cp.AX[cp.GEN[j]].T
    # all matrices have uniform positive scale 1, 8 or 4*den
    at=np.flatnonzero(Y.ravel())[0];sc=int(X.ravel()[at])//int(Y.ravel()[at]);req(sc>0 and np.array_equal(X,sc*Y),'actual_CP15_restriction',Y.size)
actions=[];counts=[]
for j in range(35):
    if j<4:A=nearest(j)
    elif j<10:A=coord(j-4)
    elif j<34:A=smat(*pauli(1<<(j-10)))
    else:A=tau8
    verify_restriction(A,j);a,n=map_action(A,str(j));actions.append(a);counts.append(n);del A
# Find an explicit intertwiner with CP16's 15-bit glued labels. Solve
# linear homogeneous equations X A_g = B_g X on all 225 entries.
def enc(t):return (t[0]&31)|((t[1]&31)<<5)|((t[0]>>5)<<10)
def dec(v):
    x=v&31;z=(v>>5)&31;y=v>>10;return [x|(y<<5),z|(y<<5),(x^z)|(y<<5)]
def cp16_act(v,a):
    t=dec(v);out=[0]*3
    for j in range(3):out[a['permutation'][j]]=app(a['matrices'][j],t[j])
    req(out[0]>>5==out[1]>>5==out[2]>>5 and not ((out[0]^out[1]^out[2])&31),'CP16_action_on_gluing');return enc(out)
stdacts=[[cp16_act(1<<i,a) for i in range(15)] for a in old['generator_actions']]
eq=[]
for A,B in zip(actions,stdacts):
    for i in range(15):
        for k in range(15):
            row=0
            for j in cp.bits(A[i]):row^=1<<(15*j+k)
            for j in range(15):
                if B[j]>>k&1:row^=1<<(15*i+j)
            eq.append(row)
def nullbasis(rows,n):
    piv={}
    for r in rows:
        r=int(r)
        while r:
            k=r.bit_length()-1
            if k in piv:r^=piv[k]
            else:piv[k]=r;break
    out=[]
    for j in range(n):
        if j in piv:continue
        r=1<<j
        for k,row in sorted(piv.items()):
            if par(r&row):r|=1<<k
        out.append(r)
    return out,len(piv)
nb,rk=nullbasis(eq,225);print('intertwiner nullity',len(nb),'rank',rk,flush=True)
req(len(nb)<=12,'bounded_intertwiner_search')
def weight(a):return 0 if not a else 1 if par((a&31)&(a>>5)) else 2
wby={int(c):tuple(rep_weights[j]) for c,j in basis_reps.items()}; # actual character can have multiple joint patterns? check
for c,w in zip(labels,rep_weights):
    if c:req(tuple(w)==wby[int(c)],'grade_unique_channel_weights')
sol=[]
for word in range(1,1<<len(nb)):
    z=app(nb,word);B=[(z>>(15*j))&32767 for j in range(15)]
    if len(ind(B))!=15:continue
    ok=True
    for c,m in mult.items():
        if c==0:continue
        t=dec(app(B,c));w=tuple(map(weight,t));
        if w!=wby[c] or (64 if sorted(w)==[0,2,2] else 8)!=m:ok=False;break
    if ok:sol.append(B)
print('registered intertwiners',len(sol),flush=True);req(bool(sol),'full_grade_crosswalk')
B=sol[0];tab=np.array([app(B,c) for c in range(32768)],dtype=np.int64)
for A,C in zip(actions,stdacts):req(all(app(B,a)==app(C,b) for a,b in zip(A,B)),'intertwiner_basis_equivariance',15)
for c in range(32768):
    w=tuple(map(weight,dec(int(tab[c]))));m=468 if not c else 64 if sorted(w)==[0,2,2] else 8 if sorted(w)==[1,1,2] else 0
    req(mult.get(c,0)==m,'all_32768_grade_dimensions')
# The dual of B gives actual phase characters in CP16 coordinates:
# phase word p = B^T k, since k dot (B c) = (B^T k) dot c.
standard_phase_words=[sum((x>>i&1)<<j for j,x in enumerate(B)) for i in range(15)]
req(len(ind(standard_phase_words))==15,'dual_phase_basis_rank')
# Match the involution census to the 1,488 marked local axes, using the
# explicit dual pairing (not an inference from equal counts). The coordinates
# of a functional are (u,v,w) paired with (x1,x2,y).
axis_phase=[]
for i,a in enumerate(old['quadratic_coordinates']):
    x,y=int(a)&31,int(a)>>5;j=i//496
    k=(y if j!=1 else 0)|((y if j!=0 else 0)<<5)|(x<<10)
    axis_phase.append(app(standard_phase_words,k))
req(len(set(axis_phase))==1488 and set(axis_phase)==set(np.flatnonzero(walsh==4372)), 'axis_dual_phase_bijection',1488)
req(trhist=={4371:1488,275:31279},'all_nonidentity_involution_traces',32767)
# Equivariance of this correspondence is verified on all 35 generators:
# conjugation acts dually to the induced map on character columns.
for j,A in enumerate(actions):
    for i,k in enumerate(axis_phase):
        target=axis_phase[int(cp.GEN[j,i])]
        req(all(par(target&col)==(k>>t&1) for t,col in enumerate(A)),'axis_phase_equivariance',15)
# Independent elementary verification: RM(2,4) is spanned by weight-four
# words. This supports the use of the standard code-VOA generation theorem.
rm_basis=[65535]+[sum(1<<a for a in range(16) if a>>j&1) for j in range(4)]+[sum(1<<a for a in range(16) if a>>i&1 and a>>j&1) for i,j in combinations(range(4),2)]
rm=cp.span(rm_basis);rm4=ind(sorted(a for a in rm if a.bit_count()==4));req(len(rm)==2048 and len(rm4)==11 and cp.span(rm4)==rm,'RM24_weight4_generation',2048)
# A deliberately out-of-kernel Pauli (does not fix at least one local root).
neg=next(i for i in range(24) if any(cp.hp(1<<i,r) for r in L));p,s=pauli(1<<neg);bad=int(np.count_nonzero(s[local_ids]!=1));req(bad>0,'out_of_kernel_negative_control')
# Independent lattice subframe check: roots in each block span exactly the
# standard scaled E8 lattice, using 4(e_i +/- e_j) and one 2(1,...,1).
from sympy.matrices.normalforms import hermite_normal_form
import sympy as sp
lattice_index=[]
for j,ix in enumerate(cp.locsets):
    A=sp.Matrix(cp.raw[ix,8*j:8*j+8].T.tolist());E=hermite_normal_form(A);K=sp.eye(8);std=hermite_normal_form(sp.Matrix.hstack(*[4*(K[:,i]-K[:,7]) for i in range(7)],8*K[:,7],2*sp.ones(8,1)))
    req(E==std and abs(E.det())==4**8,'local_root_lattice_exact');lattice_index.append(int(abs(E.det())))
# all arrays are deterministically reproducible from this program.
out=dict(scope='Explicit 2^15 subgroup in full classical Griess action; exact grading and equivariance crosswalk to CP16, full stabilizer identification using standard lattice-VOA correspondence and Shimakura theorem.',inputs={f:sha(f) for f in ['monster_frame_order_experiment.py','monster_frame_order_results.json','monster_shimakura_results.json','monster_triality_experiment.py','monster_triality_results.json','monster_nearest_lift_results.json','monster_symmetry_lift_results.json']},local_Pauli_Lagrangian=L,candidate_generators=[{'pauli_label':r,'sign':s,'tau_conjugated':t} for t in [False,True] for r,s in [(0,1)]+[(r,0) for r in L]],selected_candidate_indices=sel,candidate_words_in_basis=relations,kernel_order=32768,full_fixed_dimension=int(mult[0]),orbit_sizes=dict(orbit_hist),character_multiplicity_histogram=dict(Counter(mult.values())),trace_histogram_irreducible=dict(trhist),phase_basis_hashes=[{'permutation':digest(p),'sign':digest(s)} for p,s in chosen],full_action_character_maps=actions,transformed_matrix_nonzero_counts=counts,CP16_character_maps=stdacts,intertwiner_rank=rk,intertwiner_nullity=len(nb),valid_intertwiners=sol,selected_intertwiner=B,standard_dual_phase_words=standard_phase_words,character_basis_label_sha256=digest(labels),character_multiplicities=[int(mult.get(c,0)) for c in range(32768)],local_raw_lattice_determinants=lattice_index,restriction_order=old['restriction_group_order'],conditional_full_group_order=old['restriction_group_order']*32768,negative_control=dict(pauli_generator=neg,local_coordinates_changed=bad),axis_to_phase_words=axis_phase,RM24_weight4_basis=rm4,checks=dict(checks))
(ROOT/'monster_phase_kernel_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS',out['kernel_order'],out['conditional_full_group_order'],flush=True)
