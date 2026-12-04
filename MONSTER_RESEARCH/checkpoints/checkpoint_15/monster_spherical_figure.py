"""Render one exact circle-arrangement candidate from the research note.
Requires numpy and matplotlib. The raster fill is sampled for illustration;
curve locations follow the analytic parameters. No fit to the Paint image.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from itertools import product
from math import sqrt

OUT=Path(__file__).resolve().parent
h=1/sqrt(3)
a=np.sqrt(1-h*h)
t=np.linspace(0,2*np.pi,1001)
orange=np.array([0.98,0.55,0.22])
green=np.array([0.45,0.71,0.53])
background=np.array([0.97,0.97,0.94])
ink='#26312d'
fig,axes=plt.subplots(1,3,figsize=(15,5.6),facecolor='white',gridspec_kw={'width_ratios':[1,1,1.08]})
fig.subplots_adjust(left=.035,right=.98,top=.79,bottom=.18,wspace=.16)
fig.text(.04,.94,'From the planar circle pattern to spherical closure',fontsize=21,fontweight='bold',color=ink)
fig.text(.04,.885,'One exact geometric interpretation of the sketch  •  Orange: single-cap regions   •  Green: two-cap lenses',fontsize=11.5,color='#41514a')

def base(ax,title,subtitle):
    ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title,fontsize=14,fontweight='bold',color=ink,pad=12)
    ax.text(.5,-.055,subtitle,ha='center',va='top',transform=ax.transAxes,fontsize=10,color='#41514a',linespacing=1.4)

def colors(count,valid=None):
    rgb=np.zeros((*count.shape,3))+background
    rgb[count==1]=orange
    rgb[count==2]=green
    if valid is not None: rgb[~valid]=1
    return rgb

# Infinite planar version, displayed on a finite crop.
ax=axes[0]; r=1/sqrt(2); extent=1.48
x=np.linspace(-extent,extent,900); X,Y=np.meshgrid(x,x)
count=np.zeros(X.shape,dtype=np.uint8)
centres=list(product(range(-2,3),repeat=2))
for i,j in centres: count+=(X-i)**2+(Y-j)**2<r*r
ax.imshow(colors(count),extent=[-extent,extent,-extent,extent],origin='lower',interpolation='nearest')
for i,j in centres:
    ax.add_patch(Circle((i,j),r,fill=False,edgecolor=ink,lw=1.1))
for i,j in product((-.5,.5),repeat=2): ax.plot(i,j,'o',color=ink,ms=3.8)
ax.add_patch(Circle((0,0),1-r,fill=False,edgecolor='#9b4922',lw=1.4,ls='--'))
ax.set(xlim=(-extent,extent),ylim=(-extent,extent))
base(ax,'1  Planar continuation','Equal radius d/√2; four circles meet\nat each square-grid corner.')

# Five relevant circles in the north-pole stereographic chart.
ax=axes[1]; extent=.86
x=np.linspace(-extent,extent,900); U,W=np.meshgrid(x,x); r2=U*U+W*W
xyz=np.array([2*U/(1+r2),2*W/(1+r2),(1-r2)/(1+r2)])
count=np.sum(np.abs(xyz)>h,axis=0)
ax.imshow(colors(count),extent=[-extent,extent,-extent,extent],origin='lower',interpolation='nearest')
R=np.sqrt((1-h)/(1+h)); Rc=1/h; Rn=np.sqrt(1/h**2-1)
ax.add_patch(Circle((0,0),R,fill=False,edgecolor=ink,lw=1.5))
for cx,cy in [(Rc,0),(-Rc,0),(0,Rc),(0,-Rc)]:
    ax.add_patch(Circle((cx,cy),Rn,fill=False,edgecolor=ink,lw=1.5))
ri=np.sqrt((1-a)/(1+a)); ax.add_patch(Circle((0,0),ri,fill=False,edgecolor='#9b4922',lw=1.5,ls='--'))
# The inscribed square and octagon are reference polygons, not cap boundaries.
v=1/(sqrt(3)+1)
ax.plot([v,-v,-v,v,v],[v,v,-v,-v,v],color='#4b5751',lw=.9,ls=':')
angles=np.linspace(0,2*np.pi,9)
ax.plot(R*np.cos(angles),R*np.sin(angles),color='#b83e35',lw=1.25,alpha=.9)
for i,j in product((-v,v),repeat=2): ax.plot(i,j,'o',color=ink,ms=4.1)
ax.set(xlim=(-extent,extent),ylim=(-extent,extent))
base(ax,'2  Five-circle local chart','Stereographic view; four neighbouring\ncap circles clip the central region.')

# Orthographic view of the exact sphere. One cap per signed coordinate axis.
ax=axes[2]; extent=1.025
view=np.array([2.8,2.0,2.5]); view/=np.linalg.norm(view)
right=np.cross([0,0,1.],view); right/=np.linalg.norm(right)
up=np.cross(view,right)
x=np.linspace(-extent,extent,1050); U,W=np.meshgrid(x,x); rr=U*U+W*W; valid=rr<=1
P=right[:,None,None]*U+up[:,None,None]*W+view[:,None,None]*np.sqrt(np.maximum(0,1-rr))
count=np.sum(np.abs(P)>h,axis=0)
ax.imshow(colors(count,valid),extent=[-extent,extent,-extent,extent],origin='lower',interpolation='nearest')
for i in range(3):
    j,k=[z for z in range(3) if z!=i]
    for s in (-1,1):
        Q=np.zeros((3,len(t))); Q[i]=s*h; Q[j]=a*np.cos(t); Q[k]=a*np.sin(t)
        uu=right@Q; ww=up@Q; vv=view@Q
        uu[vv<0]=np.nan; ww[vv<0]=np.nan
        ax.plot(uu,ww,color=ink,lw=1.5)
for v in product((-h,h),repeat=3):
    q=np.array(v)
    if view@q>0: ax.plot(right@q,up@q,'o',color=ink,ms=5)
ax.add_patch(Circle((0,0),1,fill=False,edgecolor=ink,lw=1.35))
ax.set(xlim=(-extent,extent),ylim=(-extent,extent))
base(ax,'3  Spherical closure','6 single regions, 12 lenses, 8 triple\nvertices and 24 boundary arcs globally.')
fig.text(.04,.045,'Construction: unit sphere cut by xᵢ = ±1/√3.  Reference square/octagon in red/dotted lines; dashed circle marks a centred inscribed circle.',fontsize=10,color='#41514a')
fig.savefig(OUT/'monster_spherical_geometry.png',dpi=180,bbox_inches='tight',pad_inches=.25)
