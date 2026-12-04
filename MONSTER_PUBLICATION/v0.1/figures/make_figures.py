"""Exact-definition illustrations and retained-certificate tables, no research reruns.
All numerical science is read from accepted records or displayed formulas.
PDF and SVG are vector exports. See FIGURE_REGISTER.json for provenance.
"""
from pathlib import Path
import json, math, hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
ROOT=Path(__file__).resolve().parents[1];HERE=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'savefig.bbox':'tight'})
records=[]
def save(fig,name,source,description):
    for ext in ['pdf','svg']:fig.savefig(HERE/(name+'.'+ext),metadata={'Creator':'MONSTER-PUBLICATION-02 exact figure source'})
    plt.close(fig);records.append(dict(name=name,source=source,description=description,kind='illustration of accepted definitions/certificates; no new experiment'))
def panel(ax,title):ax.set_title(title,loc='left',fontweight='bold');ax.axis('off')
def box(ax,xy,w,h,text,color='#e8f1f4'):
    ax.add_patch(Rectangle(xy,w,h,facecolor=color,edgecolor='#164e63',lw=1.2));ax.text(xy[0]+w/2,xy[1]+h/2,text,ha='center',va='center')
def arrow(ax,a,b):ax.add_patch(FancyArrowPatch(a,b,arrowstyle='->',mutation_scale=12,color='#164e63'))
fig,axs=plt.subplots(1,3,figsize=(11,3.1))
ax=axs[0];h=1/math.sqrt(3);r0=math.sqrt((1-h)/(1+h));r1=math.sqrt(1/h**2-1)
for c in [(1/h,0),(-1/h,0),(0,1/h),(0,-1/h)]:ax.add_patch(Circle(c,r1,fill=False,color='#b86b35',lw=1))
ax.add_patch(Circle((0,0),r0,fill=False,color='#164e63',lw=2))
for k in range(24):
    t=k*math.pi/12;ax.plot([0,r0*math.cos(t)],[0,r0*math.sin(t)],color='#9eb8c0',lw=.4)
ax.set(xlim=(-1,1),ylim=(-1,1),aspect='equal');panel(ax,'A  Adopted cap chart')
pos={v:((v&1)+.45*((v>>2)&1),((v>>1)&1)+.3*((v>>2)&1)) for v in range(8)}
for ax,title,support in [(axs[1],'B  Star at 0',{0,1,2,4}),(axs[2],'C  Shortest path',{0,1,3,7})]:
    for v in range(8):
        for j in range(3):
            w=v^(1<<j)
            if v<w:ax.plot([pos[v][0],pos[w][0]],[pos[v][1],pos[w][1]],color='#aab8bd',lw=1)
    for v,(x,y) in pos.items():ax.scatter(x,y,s=100,c='#c57139' if v in support else '#e6edf0',edgecolors='#164e63',zorder=3);ax.text(x+.07,y-.08,str(v),fontsize=9)
    ax.set(xlim=(-.15,1.7),ylim=(-.2,1.5),aspect='equal');panel(ax,title)
save(fig,'I_geometry','CP02 §1; CP06 §1','Exact stereographic cap parameters; Boolean cube star and path support. Radial chart guides are 15 degree reference directions, not cap boundaries.')
fig,ax=plt.subplots(figsize=(10,2.5));ax.set(xlim=(0,10),ylim=(0,2.6));panel(ax,'Selection within a fixed labelled channel cycle')
vals=['524,880\nchannel cycle','12\nproper cube rotations','4\nchannel swap','2\nreflection-invariant\nmoving supports']
for i,t in enumerate(vals):box(ax,(i*2.55,.55),2.1,1.1,t)
for i in range(3):arrow(ax,(i*2.55+2.1,1.1),((i+1)*2.55,1.1))
save(fig,'I_selection','CP06 §§4–5','Conditional census; full spatial reflection symmetry of the whole code instead yields zero.')
fig,axs=plt.subplots(1,2,figsize=(10,3));
for ax,title in zip(axs,['A  Directed boundary reconstruction','B  Eight-cell source mode']):panel(ax,title)
ax=axs[0]
for x in range(4):
    for y in range(3):ax.add_patch(Rectangle((x,y),.82,.82,fill=False,edgecolor='#9eb8c0'))
ax.plot([-.4,2.4,2.4],[.4,.4,3.3],color='#c57139',lw=2);ax.scatter([2.4],[.4],s=80,c='#164e63');ax.text(-.4,-.5,'probe',fontsize=9);ax.text(2.5,3.2,'output',fontsize=9)
ax.set(xlim=(-.6,4.2),ylim=(-.7,3.6));ax.text(.1,3.25,'Increasing x; decreasing y',fontsize=9)
ax=axs[1]
for v,(x,y) in pos.items():
    for j in range(3):
        w=v^(1<<j)
        if v<w:ax.plot([x,pos[w][0]],[y,pos[w][1]],color='#aab8bd')
    ax.scatter(x,y,s=450,c='#e6edf0',edgecolors='#164e63',zorder=3);ax.text(x,y,'t' if v.bit_count()%2==0 else r'$\omega^h t$',ha='center',va='center',fontsize=10,zorder=4)
ax.set(xlim=(-.25,1.8),ylim=(-.25,1.6),aspect='equal')
save(fig,'II_network','CP08 §5; CP13 §3','Unique target-crossing path used by decoder; source update values on a 2×2×2 patch, with sign h evaluated at each cell.')
fig,ax=plt.subplots(figsize=(10,3.1));panel(ax,'Six sector products in the adopted Griess normalization');ax.set(xlim=(0,10),ylim=(0,3))
box(ax,(.2,1.8),2.4,.8,'U = Sym²(R²⁴)\n300');box(ax,(3.8,1.8),2.4,.8,'V = short lines\n98,280');box(ax,(7.4,1.8),2.4,.8,'W = S ⊗ R²⁴\n98,304')
ax.text(5,1,'UU → U      UV → V      UW → W\nVV → U + V      VW → W      WW → U + V',ha='center',va='center',linespacing=1.8)
ax.text(5,.2,'36 edges in two algebra colors + one uniform spin seed → 196,884 dimensions',ha='center',fontsize=10)
save(fig,'III_sectors','CP04 §§2–3; CP05 §§4–5','Sector incidence and constructive generation; arrows summarize formulas, not additional interactions.')
fig,axs=plt.subplots(1,2,figsize=(10,3))
ax=axs[0];panel(ax,'A  Restricted axes');ax.set(xlim=(0,5),ylim=(0,3))
for j in range(3):box(ax,(.1,j*.9),1.3,.65,f'factor {j+1}')
box(ax,(2,.6),2.7,1.4,'31 nonzero binary labels\n× 16 axes per fiber\n= 496 axes per factor');arrow(ax,(1.4,1.2),(2,1.2))
ax=axs[1];panel(ax,'B  Full weight-two grade census');ax.axis('off')
table=ax.table(cellText=[['1','468','468'],['93','64','5,952'],['23,808','8','190,464'],['8,866','0','0']],colLabels=['Labels','Dimension','Contribution'],loc='center',cellLoc='center');table.auto_set_font_size(False);table.set_fontsize(10);table.scale(1,1.6)
save(fig,'IV_grading','CP15 §§3–4; CP17 §§3–5','Accepted exact grade multiplicities; 32,768 labels and total dimension 196,884.')
fig,ax=plt.subplots(figsize=(10,2.7));panel(ax,'Keep the constructive lower bound separate from the classical upper bound');ax.set(xlim=(0,10),ylim=(0,3))
box(ax,(.1,1.2),3.8,1,'15 signed phase generators\n+ 35 normalizing actions');box(ax,(6.1,1.2),3.8,1,'Actual full subVOA bridge\n+ Shimakura stabilizer theorem')
box(ax,(2.6,.0),4.8,.8,'Equal order: 2,061,452,360,684,666,880');arrow(ax,(2,1.2),(4,.8));arrow(ax,(8,1.2),(6,.8))
save(fig,'IV_bounds','CP17 §6; GPT accepted review §4','Conditional equality; no splitting claim for the outer phase extension.')
selection=json.loads((ROOT/'frozen/checkpoint_17/monster_selection_results.json').read_text())
edges=selection['locality']['graph_edges']
fig,ax=plt.subplots(figsize=(8,5));panel(ax,'Oriented-arc registration: all 24 incidence labels')
gpos={}
for i in range(24):
    v=i%8
    other=[b if a==i else a for a,b in edges if (a==i or b==i) and (b if a==i else a)%8!=v]
    assert len(other)==1
    w=other[0]%8
    gpos[i]=(.78*pos[v][0]+.22*pos[w][0],.78*pos[v][1]+.22*pos[w][1])
for a,b in edges:ax.plot([gpos[a][0],gpos[b][0]],[gpos[a][1],gpos[b][1]],color='#164e63' if a%8==b%8 else '#b86b35',lw=1.3,zorder=1)
for i,(x,y) in gpos.items():
    ax.scatter(x,y,s=160,c=['#e8f1f4','#ffe5cb','#e5e1f3'][i//8],edgecolors='#164e63',zorder=3)
    ax.text(x,y,str(i),ha='center',va='center',fontsize=8,zorder=4)
for v,(x,y) in pos.items():ax.text(x-.055,y-.065,'v'+str(v),fontsize=8,color='#666666')
ax.set(xlim=(-.18,1.7),ylim=(-.18,1.5),aspect='equal');ax.text(.7,-.13,'Label 8j+v; blue: same start; orange: reverse arcs',ha='center',fontsize=9)
save(fig,'shared_24_labels','CP06 locality.graph_edges (retained JSON)','Exact retained 36-edge adjacency with all 24 labels; positions are a diagrammatic cube projection. Vertex grouping and edge types come from the saved registration.')
import numpy as np
old=np.zeros((6,24),dtype=int)
for j in range(3):
    for v in range(8):old[j+3*((v>>j)&1),8*j+v]=1
new=old.copy()
for a,b in [(1,6),(10,13),(19,20)]:new[:,[a,b]]=new[:,[b,a]]
fig,axs=plt.subplots(2,1,figsize=(10,4.2),sharex=True)
for ax,data,title in zip(axs,[old,new],['Old square-face ports: 3 octad pair unions','Reconnected d = 0 star ports: 15 octad pair unions']):
    ax.imshow(data,cmap=matplotlib.colors.ListedColormap(['#ffffff','#236a80']),vmin=0,vmax=1,aspect='auto')
    ax.set_yticks(range(6),['x−','y−','z−','x+','y+','z+']);ax.set_title(title,loc='left',fontsize=11)
    for q in [7.5,15.5]:ax.axvline(q,color='#c57139',lw=2)
    ax.set_xticks(range(24));ax.tick_params(labelsize=8)
axs[-1].set_xlabel('Incidence coordinate 8j+v; filled cells show port membership')
fig.tight_layout()
save(fig,'shared_ports','CP12 §§1–2, exact swap table','Membership matrices before and after the three retained swaps for d=0; no physical translations are implied.')
fig,axs=plt.subplots(1,2,figsize=(10,3.2))
ax=axs[0];panel(ax,'A  Three-symbol slope transfer');ax.set(xlim=(0,5),ylim=(0,3))
for i in range(3):ax.text(.05,2.4-i*.9,f'x{i}',ha='center');ax.text(4.8,2.4-i*.9,f'y{i}',ha='center')
box(ax,(1,.5),2.7,2,'Tₕ = P + ωʰJ\n\nP fixes transverse plane\nωʰ acts on balanced line')
for i in range(3):arrow(ax,(.3,2.4-i*.9),(1,2.4-i*.9));arrow(ax,(3.7,2.4-i*.9),(4.5,2.4-i*.9))
ax=axs[1];panel(ax,'B  Residual cycle from two routings');ax.set(xlim=(-.2,3.4),ylim=(-.4,2.7))
sq=[(0,0),(2.5,0),(2.5,1.8),(0,1.8)]
ax.plot([0,0,2.5,2.5],[0,1.8,1.8,0],color='#164e63',lw=3,label='route A')
ax.plot([0,2.5],[0,0],color='#c57139',lw=3,label='route B')
ax.scatter([0,2.5],[0,0],s=60,color='#164e63');ax.text(1.25,2.2,'same endpoint residual ∂e',ha='center',fontsize=9);ax.text(1.25,-.35,'route A + route B is a cycle',ha='center',fontsize=9);ax.legend(loc='center',frameon=False,fontsize=9)
save(fig,'II_transfer_cycle','CP08 §3; CP13 §5','Transfer decomposition; schematic elementary-square example of the general difference of two tree paths with the same endpoints. Not a newly executed witness.')
fig,ax=plt.subplots(figsize=(10,2.7));panel(ax,'Information retained through a symmetry lift');ax.set(xlim=(0,10),ylim=(0,3))
for x,w,t in [(0,2,'Hexacode quotient\n2,160 actions'),(2.6,2,'Parity compatible\n144 actions'),(5.2,2,'Coordinate lifts\n576 permutations'),(7.8,2.2,'Chosen spin lifts\n576 × 2¹¹')]:box(ax,(x,1),w,1,t)
for a,b in [(2,2.6),(4.6,5.2),(7.2,7.8)]:arrow(ax,(a,1.5),(b,1.5))
ax.text(5,.3,'A quotient action, a point permutation, and a coherent group section are different requirements.',ha='center',fontsize=9)
save(fig,'III_lift_chain','CP09 §§2–5','Exact action-domain counts and the selected spin defect kernel.')
fig,ax=plt.subplots(figsize=(10,3));panel(ax,'Recovered binary geometry and phase duality');ax.set(xlim=(0,10),ylim=(0,3.2))
box(ax,(.1,1.3),2.7,1.3,'PG(4,2)\n31 nonzero points\n155 lines {a,b,a+b}')
box(ax,(3.6,1.3),2.7,1.3,'Witt pair (x,y)\nq = x·y\nB(pᵢ,dⱼ) = δᵢⱼ')
box(ax,(7.1,1.3),2.8,1.3,'S: (x₁,x₂,y)\n15 independent bits\nphase: (−1)ᵏ·ˢ')
arrow(ax,(2.8,1.95),(3.6,1.95));arrow(ax,(6.3,1.95),(7.1,1.95))
ax.text(5,.5,'The 24-bit Golay coordinates, 30-bit quadratic ambient space and 15-bit phase dual are distinct.',ha='center',fontsize=9)
save(fig,'IV_witt_dual','CP15 §4; CP16 §§2–4; CP17 §4','Exact incidence and pairing definitions; all arrows refer to the retained coordinate reconstruction, not a physical dimensional identification.')
(HERE/'FIGURE_REGISTER.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print('Created',len(records),'vector figures (PDF + SVG).')
