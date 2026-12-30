from html import escape as e
LX,LW,RX,RW=30,372,508,340;W=900;GAP=40
L=[('1','Start: the store closes for a vacation',['Main Street, July 5 to July 12','Somebody else running it? Nothing to do']),
('2','The owner puts in the dates',['In Store settings','The website stays on']),
('3','Shoppers see it before they order',['"We\'re on vacation July 5 to 12. Orders','will be ready starting July 13."']),
('4','Shoppers keep ordering',['The first day they can pick is July 13','Their card is saved, nothing is charged']),
('5','The store is open again',['The vacation line goes away by itself','The owner sees every order that came in']),
('6','The store checks with each shopper',['Do you still want it?','When do you want to pick it up?']),
('7','Does the shopper still want it?',[]),
('8','The store packs it',['From here it\'s an order like any other'])]
R={'7':('7A','The store cancels it',['Nothing was charged'],'No')}
o=[];y=20;pos={}
def box(x,y,w,i,t,ls,f='#edf3ef'):
  h=38+17*len(ls)
  o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="#2f5d50"/><text x="{x+11}" y="{y+22}" font-weight="700" font-size="14.5">113.{i} {e(t)}</text>')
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
h=box(LX,y,RX+RW-LX,'99','Objective: the store took a vacation and kept its orders',['The website was never turned off.'],'#dcebe3');H=y+h+26
top=''.join(f'<div style="margin-top:9px"><b>{a}</b><br>{b}</div>' for a,b in [
('Situation','1. Main Street\'s website is live, and shoppers order from it day and night.<br>2. The store is closing for vacation, July 5 to July 12.<br>3. Shoppers can still order, but nobody can pick up until July 13.'),
('Objective','Keep taking orders, and tell shoppers when they\'ll be ready.'),
('Before this','The store is live, and its hours are set (Workflow 83).'),
('After this','The store fills the orders that came in while it was away.')])
open('p93.html','w').write(f'''<!doctype html><meta charset=utf8><style>body{{margin:0;width:{W}px;font-family:Inter,Arial}}</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px"><span style="background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px">Picture 93</span>Workflow 113: A store goes on vacation</div><div style="margin:18px 30px 6px;border:1px solid #b7791f;background:#fff8e3;padding:5px 16px 14px;font-size:14px;line-height:1.45;width:785px">{top}</div><svg width="{W}" height="{H}" font-family="Inter,Arial" style="display:block"><defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10z"/></marker></defs>{''.join(o)}</svg>''')
