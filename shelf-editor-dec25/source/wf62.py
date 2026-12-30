W,L,R=870,40,510; BW,RW=335,310; N='107'
o=[]
def box(x,y,w,t,l,h=None,c='#edf3ef'):
    h=h or 39+17*len(l)
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#2f5d50"/><text x="{x+10}" y="{y+22}" font-size="15" font-weight="700">{t}</text>')
    for i,s in enumerate(l): o.append(f'<text x="{x+10}" y="{y+41+i*17}" font-size="13.5">{s}</text>')
    return y+h
def ar(p,t=None,tx=0,ty=0,an='start'):
    o.append(f'<path d="{p}" fill="none" stroke="#333" stroke-width="1.3" marker-end="url(#a)"/>')
    if t:o.append(f'<text x="{tx}" y="{ty}" font-size="13.5" text-anchor="{an}">{t}</text>')
m=L+BW/2; rm=R+RW/2; c=(L+BW+R)/2; G=40
y=90
def left(t,l,lab=None):
    global y
    b=box(L,y,BW,t,l); top=y; y=b+G
    return top,b
def down(b,lab=None): ar(f'M{m},{b} V{b+G-2}',lab,m+12,b+25)
def side(top,lab,t,l):
    ar(f'M{L+BW},{top+28} H{R-2}',lab,c,top+20,'middle'); return box(R,top,RW,t,l)
t1,b=left(f'{N}.1 Start: a live shelf changes',['Example: Main Street gets a new bourbon']); down(b)
t2,b=left(f'{N}.2 Does it need a new picture?',['Yes: a bottle comes off for good, a new one','is ready, or a bottle gets a new picture']); down(b,'Yes')
side(t2,'No',f'{N}.2A Shown on top of the picture',['Price, sold out, paused, back in stock','Right away, no refresh needed'])
t3,b=left(f'{N}.3 If it&#39;s new, it gets a spot',['An open spot, by its brand if there&#39;s room','No room anywhere: a new bay at the end']); down(b)
t4,b=left(f'{N}.4 Is it a recall?',['Or not legal to sell']); down(b,'No')
side(t4,'Yes',f'{N}.4A VSS refreshes the bay itself',['Doesn&#39;t count against the store'])
t5,b=left(f'{N}.5 The store gets a notice',['Which bay and shelf, and every reason','To the category manager, or the store admin','A bottle that came off can&#39;t be bought']); down(b)
t6,b=left(f'{N}.6 The store clicks Refresh this bay',['When it wants. Until then, same picture.','Also after it moves bottles itself']); down(b)
t7,b=left(f'{N}.7 Any refreshes left this month?',['One refresh = one bay']); down(b,'Yes')
side(t7,'No',f'{N}.7A Waits',['For next month, or VSS gives it more','The notice stays'])
ar(f'M{rm},{t7} V{t6+36} H{L+BW+2}')
t8,b=left(f'{N}.8 The bay is redone',['Old bottles off, new ones in, evenly spaced','No bottle is made smaller']); down(b)
ar(f'M{R+RW},{t4+28} H{R+RW+24} V{t8+36} H{L+BW+2}')
t9,b=left(f'{N}.9 A new picture is made',['One picture for the whole bay']); down(b)
t10,b=left(f'{N}.10 Does the picture pass the check?',['Every bottle there, nothing cut off']); down(b,'Yes')
side(t10,'No',f'{N}.10A VSS fixes it',['Shoppers still see the old picture','It doesn&#39;t use up another refresh'])
ar(f'M{rm},{t10} V{t9+28} H{L+BW+2}')
t11,b=left(f'{N}.11 The new picture goes live',['The notice clears by itself']); down(b)
b=box(L,y,R+RW-L,f'{N}.99 Objective: the shelves show what the store sells',['The store picks when, and the cost stays under control.'],60,'#dcebe3')
H=b+30
open('fp/p62.html','w').write(f'''<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Inter,Arial"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0L8,4L0,8z"/></marker></defs><rect width="{W}" height="58" fill="#213c35"/><rect x="22" y="14" width="116" height="32" rx="7" fill="#ffd45e"/><text x="80" y="36" font-size="18" font-weight="700" text-anchor="middle">Picture 62</text><text x="156" y="36" font-size="18" font-weight="700" fill="#fff">Workflow {N}: Shelf refresh (checked again)</text>{"".join(o)}</svg>''')
