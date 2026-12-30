from html import escape as e
LX,LW,RX,RW=30,372,508,340;W=900;GAP=40
L=[('1','Start: a bottle on the shelf isn\'t sold anymore',['Bulleit is not active in the store\'s POS','We check each version, the live one first']),
('2','Shoppers can\'t buy it, right away',['They can still look at it','It says Currently unavailable','In an open order? The store is told']),
('3','The store gets a notice',['On Home: 1 bottle needs to come off','It says which bay, or bays']),
('4','The store opens that bay',['One click takes it there','Every bottle that has to come off is marked']),
('5','Does the store want to take it off now?',['It\'s up to the store']),
('6','The store takes it off by hand',['It moves the others so the shelf looks good','New bottles can fill the empty spots','It goes in Removed in the last 30 days']),
('7','The store clicks Refresh this bay',['Only that bay is made again','One still on it? It says so first']),
('8','Any refreshes left this month?',['One refresh = one bay','A recall: VSS does it, and it doesn\'t count']),
('9','The bay is made again',['VSS checks it before shoppers see it','If it\'s wrong, VSS fixes it, no extra refresh']),
('10','The new bay goes live',['The notice clears by itself'])]
R={'5':('5A','The notice stays',['Until the store takes it off','Sold again? The notice clears by itself'],'No'),
'8':('8A','It waits',['For next month, or VSS gives it more'],'No')}
o=[];y=20;pos={}
def box(x,y,w,i,t,ls,f='#edf3ef'):
  h=38+17*len(ls)
  o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="#2f5d50"/><text x="{x+11}" y="{y+22}" font-weight="700" font-size="14.5">108.{i} {e(t)}</text>')
  for k,l in enumerate(ls): o.append(f'<text x="{x+11}" y="{y+41+17*k}" font-size="13">{e(l)}</text>')
  return h
def ln(p): o.append(f'<polyline points="{p}" fill="none" stroke="#222" stroke-width="1.3" marker-end="url(#a)"/>')
def tx(x,y,t): o.append(f'<text x="{x}" y="{y}" font-size="13">{t}</text>')
for i,t,ls in L:
  h=box(LX,y,LW,i,t,ls);bh=h
  if i in R:
    a,b,c,w=R[i];rh=box(RX,y,RW,a,b,c);pos[a]=(y,rh)
    ln(f'{LX+LW},{y+22} {RX},{y+22}');tx(445,y+16,w);bh=max(h,rh)
  pos[i]=(y,h);y2=y+(bh if i=='x' else h)+GAP
  ln(f'{LX+LW/2},{y+h} {LX+LW/2},{y2}')
  if i in R: tx(LX+LW/2+12,y+h+24,'Yes')
  y=y2
h=box(LX,y,RX+RW-LX,'99','Objective: Bulleit is off the bay, and the shelf looks good',['The store does it by hand. The system never takes a bottle off by itself.'],'#dcebe3');H=y+h+26
for a,t0 in (('5A','4'),('8A','7')):
  yr,_=pos[a];t=pos[t0][0]+30; ln(f'{RX+RW/2},{yr} {RX+RW/2},{t} {LX+LW},{t}')
top=''.join(f'<div style="margin-top:9px"><b>{a}</b><br>{b}</div>' for a,b in [
('Situation','1. Main Street\'s website is live, and shoppers see its bourbon bay.<br>2. That bay was made last week.<br>3. Today the store stopped selling Bulleit, but it\'s still on the bay.'),
('Objective','Get Bulleit off the bay, and keep the shelf looking good.'),
('Before this','Workflow 1: we read the store\'s POS and see what isn\'t active.'),
('After this','Shoppers see the new bay. If the store sells Bulleit again, it needs a shelf: Workflow 107.')])
open('p91.html','w').write(f'''<!doctype html><meta charset=utf8><style>body{{margin:0;width:{W}px;font-family:Inter,Arial}}</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px"><span style="background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px">Picture 91</span>Workflow 108: Taking a bottle off the shelf</div><div style="margin:18px 30px 6px;border:1px solid #b7791f;background:#fff8e3;padding:5px 16px 14px;font-size:14px;line-height:1.45;width:785px">{top}</div><svg width="{W}" height="{H}" font-family="Inter,Arial" style="display:block"><defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10z"/></marker></defs>{''.join(o)}</svg>''')
