"""Create a static portfolio preview from the validated CSVs (requires Matplotlib)."""
from validate_data import validate, ROOT
from collections import Counter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

s = validate()
navy, teal, muted, light, orange = '#17344B', '#166A73', '#546778', '#DDE7EA', '#E69F54'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':muted,'xtick.color':muted,'ytick.color':muted,'text.color':navy})
fig = plt.figure(figsize=(13.6,8.5),facecolor='white')
gs = fig.add_gridspec(2,2,left=.16,right=.94,bottom=.115,top=.76,hspace=.65,wspace=.38,width_ratios=[1.25,1])
fig.text(.08,.945,'WSLR  |  WHERE MUSIC MATTERS',fontsize=25,weight='bold',color=navy)
fig.text(.08,.902,'28 years of musical taste · 1999–2026',fontsize=15,color=muted)
fig.text(.08,.84,'1,400',size=26,weight='bold',color=teal);fig.text(.19,.847,'Top 50 entries',size=12,color=muted)
fig.text(.40,.84,'549',size=26,weight='bold',color=teal);fig.text(.48,.847,'Primary artists',size=12,color=muted)
fig.text(.68,.84,'112',size=26,weight='bold',color=teal);fig.text(.76,.847,'Big Four awards',size=12,color=muted)

a=fig.add_subplot(gs[0,0]); years=np.array([int(y) for y in s['artist_diversity_by_year']]); vals=np.array(list(s['artist_diversity_by_year'].values()))
a.plot(years[years<2009],vals[years<2009],marker='o',ms=3,color=orange,lw=2.2,label='Retrospective')
a.plot(years[years>=2009],vals[years>=2009],marker='o',ms=3,color=teal,lw=2.2,label='Contemporaneous')
a.set_title('Artist diversity remained broad',loc='left',weight='bold',fontsize=13,pad=12)
a.set_ylim(30,50); a.set_yticks([30,35,40,45,50]); a.set_xticks([1999,2005,2010,2015,2020,2026]);a.grid(axis='y',color=light,linewidth=.7);a.set_axisbelow(True)
a.set_ylabel('Distinct primary artists')
a.legend(loc='lower left',frameon=False,ncol=2,fontsize=9)
a.tick_params(length=0)

a=fig.add_subplot(gs[0,1]); names=['2000s','2010s']; matched=[s['decade_overlap'][y]['Both Lists'] for y in ('2000','2010')]
a.barh(names,matched,color=teal,height=.48);a.barh(names,[100-x for x in matched],left=matched,color=light,height=.48)
for i,x in enumerate(matched): a.text(x/2,i,f'{x}%',ha='center',va='center',weight='bold',color='white',fontsize=14);a.text(x+(100-x)/2,i,f'{100-x}%',ha='center',va='center',color=navy,fontsize=11)
a.set_xlim(0,100);a.invert_yaxis();a.set_xticks([]);a.tick_params(length=0)
a.set_title('Calculated rankings vs. personal taste',loc='left',weight='bold',fontsize=13,pad=12)
a.text(0,-.18,'Shared songs   /   Personal-list songs absent from model',transform=a.transAxes,fontsize=10,color=muted)

a=fig.add_subplot(gs[1,0]); data=s['all_time_appearance_leaders']; labels=[('King Gizzard &\nthe Lizard Wizard' if n.startswith('King Gizzard') else n) for n,v in data]; vals=[v for n,v in data];a.barh(labels,vals,color=[teal]+[light]*(len(vals)-1),height=.62);a.invert_yaxis();a.set_xlim(0,19)
for i,v in enumerate(vals):a.text(v+.25,i,str(v),va='center',weight='bold')
a.set_xticks([]);a.tick_params(length=0,labelsize=10);a.set_title('Most Top 50 appearances',loc='left',weight='bold',fontsize=13,pad=12)
a=fig.add_subplot(gs[1,1]);data=s['award_leaders'][:3];a.barh([x[0] for x in data],[x[1] for x in data],color=[teal,light,light],height=.52);a.invert_yaxis();a.set_xlim(0,6)
for i,(_,v) in enumerate(data):a.text(v+.1,i,str(v),va='center',weight='bold')
a.set_xticks([]);a.tick_params(length=0);a.set_title('Coldplay leads the Big Four',loc='left',weight='bold',fontsize=13,pad=12)
fig.text(.08,.036,'Source: WSLR final CSV exports. 1999–2008 retrospective; 2009–2026 contemporaneous. Weekly simulations excluded.',fontsize=9,color=muted)
fig.savefig(ROOT/'images'/'analysis-overview.png',dpi=145,facecolor='white')
