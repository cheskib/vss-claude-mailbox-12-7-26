import sys
N=sys.argv[1]
W,L,R=860,40,510; BW,RW=335,300
o=[]
def box(x,y,w,t,l,h=56,c='#edf3ef'):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#2f5d50"/><text x="{x+10}" y="{y+22}" font-size="15" font-weight="700">{t}</text>')
    for i,s in enumerate(l): o.append(f'<text x="{x+10}" y="{y+41+i*17}" font-size="13.5">{s}</text>')
def ar(p,t=None,tx=0,ty=0,an='start'):
    o.append(f'<path d="{p}" fill="none" stroke="#333" stroke-width="1.3" marker-end="url(#a)"/>')
    if t:o.append(f'<text x="{tx}" y="{ty}" font-size="13.5" text-anchor="{an}">{t}</text>')
m=L+BW/2; rm=R+RW/2; y=[90+i*100 for i in range(9)]
box(L,y[0],BW,f'{N}.1 Start: VSS clicks Create New Version',['Example: Orlander&#39;s, Whiskey'])
ar(f'M{m},{y[0]+56} V{y[1]-2}')
box(L,y[1],BW,f'{N}.2 The box opens with the shelves',['One style for all of Whiskey, 3 shelves'])
ar(f'M{m},{y[1]+56} V{y[2]-2}')
box(L,y[2],BW,f'{N}.3 Is there a default order?',['The store&#39;s own first, then the VSS one'])
ar(f'M{L+BW},{y[2]+28} H{R-2}','No',(L+BW+R)/2,y[2]+20,'middle')
box(R,y[2],RW,f'{N}.3A VSS sets the order',['By size or by height'])
ar(f'M{m},{y[2]+56} V{y[3]-2}','Yes',m+12,y[2]+82)
box(L,y[3],BW,f'{N}.4 Use the default?',['It&#39;s already picked'])
ar(f'M{L+BW},{y[3]-22+50} H{(L+BW+R)/2} V{y[2]+42} H{R-2}','Different',L+BW+6,y[3]+46)
ar(f'M{rm},{y[2]+56} V{y[3]-2}')
box(R,y[3],RW,f'{N}.5 Set this as the default?',['A box VSS can check'])
ar(f'M{rm},{y[3]+56} V{y[4]-2}','Yes',rm+12,y[3]+82)
box(R,y[4],RW,f'{N}.5A Saved as the default',['Every store starts with it'])
ar(f'M{R+RW},{y[3]+28} H{R+RW+24} V{y[5]+42} H{L+BW+2}','No, this version only',R+RW-6,y[5]+34,'end')
ar(f'M{R},{y[4]+28} H{(L+BW+R)/2} V{y[5]+18} H{L+BW+2}')
ar(f'M{m},{y[3]+56} V{y[5]-2}','Yes',m+12,y[3]+82)
box(L,y[5],BW,f'{N}.6 Has all the required data?',['Price, size, width and height'])
ar(f'M{m-60},{y[5]+56} V{y[6]-2}','Yes',m-48,y[5]+82)
ar(f'M{m+90},{y[5]+56} V{y[5]+78} H{R-20} V{y[6]+28} H{R-2}','No',R-46,y[5]+72)
box(R,y[6],RW,f'{N}.6A Stays off the shelf',['VSS sees which ones, and why'])
box(L,y[6],BW,f'{N}.7 Bottles go on the shelves',['Top shelf first. Never made smaller.'])
ar(f'M{m},{y[6]+56} V{y[7]-2}')
box(L,y[7],BW,f'{N}.8 The bay page opens',['Bottles already in place. VSS can move them.'])
ar(f'M{m},{y[7]+56} V{y[8]-2}')
box(L,y[8],R+RW-L,f'{N}.99 Objective: a new version with every ready bottle on the shelves',['Older versions stay exactly as they are.'],60,'#dcebe3')
H=y[8]+90
open('/tmp/claude-0/s/264496963436/scratchpad/fp/p50.html','w').write(f'''<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Inter,Arial"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0L8,4L0,8z"/></marker></defs><rect width="{W}" height="58" fill="#213c35"/><rect x="22" y="14" width="116" height="32" rx="7" fill="#ffd45e"/><text x="80" y="36" font-size="18" font-weight="700" text-anchor="middle">Picture 50</text><text x="156" y="36" font-size="18" font-weight="700" fill="#fff">Workflow {N}: Create a new shelf version (super admin)</text>{"".join(o)}</svg>''')
