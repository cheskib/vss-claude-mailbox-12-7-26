import sys
N=sys.argv[1]
W,L,R=870,40,510; BW,RW=335,310
o=[]
def box(x,y,w,t,l,h=56,c='#edf3ef'):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#2f5d50"/><text x="{x+10}" y="{y+22}" font-size="15" font-weight="700">{t}</text>')
    for i,s in enumerate(l): o.append(f'<text x="{x+10}" y="{y+41+i*17}" font-size="13.5">{s}</text>')
def ar(p,t=None,tx=0,ty=0,an='start'):
    o.append(f'<path d="{p}" fill="none" stroke="#333" stroke-width="1.3" marker-end="url(#a)"/>')
    if t:o.append(f'<text x="{tx}" y="{ty}" font-size="13.5" text-anchor="{an}">{t}</text>')
m=L+BW/2; rm=R+RW/2; y=[90+i*100+(26 if i>2 else 0) for i in range(9)]
c=(L+BW+R)/2
def dn(i,j,t=None,x=None):
    x=x or m
    ar(f'M{x},{y[i]+56} V{y[j]-2}',t,x+12,y[i]+82)
box(L,y[0],BW,f'{N}.1 Start: VSS clicks Create New Version',['Example: Orlander&#39;s, Whiskey'])
dn(0,1)
box(L,y[1],BW,f'{N}.2 Is there a bay style?',['One style for all of Whiskey, 3 shelves'])
ar(f'M{L+BW},{y[1]+28} H{R-2}','No',c,y[1]+20,'middle')
box(R,y[1],RW,f'{N}.2A VSS picks a style first',['Workflow 111'])
ar(f'M{rm},{y[1]+56} V{y[1]+78} H{m+60} V{y[2]-2}')
dn(1,2,'Yes')
box(L,y[2],BW,f'{N}.3 Has all the required data?',['Each bottle: UPC, picture, description,','price, size, width and height'],72)
ar(f'M{L+BW},{y[2]+28} H{R-2}','No',c,y[2]+20,'middle')
box(R,y[2],RW,f'{N}.3A Set aside: missing required data',['No price or UPC: the store, Workflow 8','Anything else: VSS fills it in','Then VSS can add it to the shelf'],92)
ar(f'M{m},{y[2]+72} V{y[3]-2}','Yes',m+12,y[2]+102)
box(L,y[3],BW,f'{N}.4 Use the default order?',['The store&#39;s own. If it has none, VSS&#39;s.','A size not on the list goes at the end.'],72)
ar(f'M{L+BW},{y[3]+28} H{R-2}','No, or none yet',c,y[3]+20,'middle')
box(R,y[3],RW,f'{N}.5 VSS sets the order',['By size or by height'])
ar(f'M{m},{y[3]+72} V{y[6]-2}','Yes',m+12,y[3]+96)
dn(3,4,None,rm)
box(R,y[4],RW,f'{N}.6 Make it the VSS default?',['A box VSS can check'])
dn(4,5,'Yes',rm)
box(R,y[5],RW,f'{N}.6A Saved as the VSS default',['For every store without its own order'])
ar(f'M{R},{y[5]+28} H{c} V{y[6]+18} H{L+BW+2}')
ar(f'M{R+RW},{y[4]+28} H{R+RW+24} V{y[6]+42} H{L+BW+2}','No, this version only',R+RW-6,y[6]+34,'end')
box(L,y[6],BW,f'{N}.7 VSS clicks Put bottles on the shelves',['Top shelf first. No bottle is made smaller.','The bay page opens with them in place.'],72)
ar(f'M{m},{y[6]+72} V{y[7]-2}')
box(L,y[7],BW,f'{N}.8 VSS looks it over',['Moves bottles if needed, then saves'])
dn(7,8)
box(L,y[8],R+RW-L,f'{N}.99 Objective: a new version with every ready bottle on the shelves',['Older versions stay exactly as they are.'],60,'#dcebe3')
H=y[8]+90
open('/tmp/claude-0/s/264496963436/scratchpad/fp/p53.html','w').write(f'''<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Inter,Arial"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0L8,4L0,8z"/></marker></defs><rect width="{W}" height="58" fill="#213c35"/><rect x="22" y="14" width="116" height="32" rx="7" fill="#ffd45e"/><text x="80" y="36" font-size="18" font-weight="700" text-anchor="middle">Picture 53</text><text x="156" y="36" font-size="18" font-weight="700" fill="#fff">Workflow {N}: Create a new shelf version (set aside)</text>{"".join(o)}</svg>''')
