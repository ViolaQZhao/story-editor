"""Base map: zones + tree plot labels + shrub patch ids. Run: python3 make_base_map.py out.png"""
import sys, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from engine.site import build_site
S=build_site('inputs/nootka_geom.json','inputs/contours.json','inputs/plots.json',1.0); c=S['cls']
# Astral Lagoon palette (Viola, 24 Nov): navy, deep teal, teal, mint, lavender
PAL=dict(navy='#00131E',deep='#074851',teal='#4A9E9B',mint='#A6CFC3',lav='#E4D5EB')
cols=['#ffffff',PAL['deep'],PAL['navy'],PAL['deep'],PAL['mint'],PAL['teal'],'#F5F2F7']  # parcels: off-white with a hint of the palette's lavender
cm={'Bigleaf maple':'#F2B84B','Red alder':'#F2785C','Sitka spruce':'#00131E','Vine maple':'#F7A6C8','Western red cedar':'#8C5A3C'}
f,ax=plt.subplots(figsize=(10,15))
ax.imshow(c,origin='lower',extent=(0,c.shape[1],0,c.shape[0]),cmap=ListedColormap(cols),vmin=0,vmax=6,interpolation='nearest')
L={'T01','T05','T07','T09','T16','T18','T22','T26','T29','T31','T14','T12','T25','T06','T24'}
for t in S['trees']:
    ax.scatter(t['x'],t['y'],s=70,color=cm[t['species']],ec='w',lw=0.8,zorder=5); left=t['id'] in L
    ax.annotate(f"{t['id']} {t['species'].replace('Western','W.')}",(t['x'],t['y']),xytext=(6,-13) if t['id']=='T23' else (-6 if left else 6,3),textcoords='offset points',ha='right' if left else 'left',fontsize=8,weight='bold',zorder=6,bbox=dict(boxstyle='round,pad=0.15',fc='white',ec='none',alpha=0.85))
off={'S05':(2.5,-3),'S04':(-2,2),'S07':(0,-2.5),'S08':(2,-1.5)}
for p in S['patches']:
    dx,dy=off.get(p['id'],(0,0)); ax.text(p['x']+dx,p['y']+dy,p['id'],fontsize=9,color='#00131E',ha='center',va='center',style='italic',weight='bold')
h=[plt.Line2D([],[],marker='o',ls='',color=v,label=k) for k,v in cm.items()]+[Patch(color=cols[5],label='Shrub patch (S01–S11)'),Patch(color=cols[4],label='Groundcover'),Patch(color=cols[2],label='Path'),Patch(color=cols[3],label='Impervious'),Patch(color=cols[6],label='Private parcel')]
ax.legend(handles=h,fontsize=8,loc='upper left',bbox_to_anchor=(1.0,1)); ax.set_aspect('equal'); ax.set_xlim(0,c.shape[1]); ax.set_ylim(0,c.shape[0])
ax.set_xlabel('m from west edge'); ax.set_ylabel('m from south edge')
ax.set_title('Nootka forest section, base map (24 Nov 2026): tree plots T01–T32, shrub patches S01–S11',fontsize=10)
plt.savefig(sys.argv[1] if len(sys.argv)>1 else 'base_map.png',dpi=130,bbox_inches='tight')
