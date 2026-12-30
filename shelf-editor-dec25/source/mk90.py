from html import escape as e
LX,LW,RX,RW=30,372,508,340;W=900;GAP=40
L=[('1','Start: a bottle isn\'t on the shelf',['We compare the store\'s POS with each','version of the shelf, the live one first']),
('2','Is all its data there?',['Its record in master, with its picture','and height, and the store\'s price']),
('3','The store gets a notice',['On Home: 1 new bottle needs a shelf','To the category manager, or the owner']),
('4','The store puts it on a shelf',['It waits on the right side of the Bay Editor','The store puts it in by hand']),
('5','Is there room on that shelf?',['No bottle is made smaller']),
('6','The store clicks Refresh this bay',['Only that bay is made again','More bottles to add? All of them first']),
('7','Any refreshes left this month?',['One refresh = one bay','VSS sets the number for each store']),
('8','The bay is made again',['VSS checks it before shoppers see it','If it\'s wrong, VSS fixes it, no extra refresh']),
('9','The new bay goes live',['The notice clears by itself'])]
R={'2':('2A','It waits until the data is there',['VSS looks in orphan data, then the','London list, then researches it','No price? The store adds it in its POS'],'No'),
'5':('5A','The store picks another place',['Another shelf, another bay,','or it clicks + Add Bay'],'No'),
'7':('7A','It waits',['For next month, or VSS gives it more'],'No')}
o=[];y=20;pos={}
def box(x,y,w,i,t,ls,f='#edf3ef'):
  h=38+17*len(ls)
  o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="#2f5d50"/><text x="{x+11}" y="{y+22}" font-weight="700" font-size="14.5">107.{i} {e(t)}</text>')
  for k,l in enumerate(ls): o.append(f'<text x="{x+11}" y="{y+41+17*k}" font-size="13">{e(l)}</text>')
  return h
def ln(p): o.append(f'<polyline points="{p}" fill="none" stroke="#222" stroke-width="1.3" marker-end="url(#a)"/>')
def tx(x,y,t): o.append(f'<text x="{x}" y="{y}" font-size="13">{t}</text>')
for i,t,ls in L:
  h=box(LX,y,LW,i,t,ls);bh=h
  if i in R:
    a,b,c,w=R[i];rh=box(RX,y,RW,a,b,c);pos[a]=(y,rh)
    ln(f'{LX+LW},{y+22} {RX},{y+22}');tx(445,y+16,w);bh=max(h,rh)
  pos[i]=(y,h);y2=y+(bh if i=='2' else h)+GAP
  ln(f'{LX+LW/2},{y+h} {LX+LW/2},{y2}')
  if i in R: tx(LX+LW/2+12,y+h+24,'Yes')
  y=y2
h=box(LX,y,RX+RW-LX,'99','Objective: Woodford is on the bay',['The store picks when, and the cost stays under control.'],'#dcebe3');H=y+h+26
yr,hr=pos['2A'];yt,ht=pos['2'];m=(LX+LW+RX)/2; ln(f'{RX},{yr+hr-14} {m},{yr+hr-14} {m},{yt+ht-12} {LX+LW},{yt+ht-12}')
for a,t0 in (('5A','4'),('7A','6')):
  yr,_=pos[a];t=pos[t0][0]+30; ln(f'{RX+RW/2},{yr} {RX+RW/2},{t} {LX+LW},{t}')
top=''.join(f'<div style="margin-top:9px"><b>{a}</b><br>{b}</div>' for a,b in [
('Situation','1. Main Street\'s website is live, and shoppers see its bourbon bay.<br>2. That bay was made last week.<br>3. Today Woodford came in. It\'s not on the bay, so shoppers don\'t see it there.'),
('Objective','Get Woodford on the bay.'),
('Before this','Workflow 1: we read the store\'s POS and find each product\'s data.'),
('After this','Shoppers see the new bay. It starts again when the next new bottle comes in.')])
open('p90.html','w').write(f'''<!doctype html><meta charset=utf8><style>body{{margin:0;width:{W}px;font-family:Inter,Arial}}</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px"><span style="background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px">Picture 90</span>Workflow 107: Adding a bottle to the shelf</div><div style="margin:18px 30px 6px;border:1px solid #b7791f;background:#fff8e3;padding:5px 16px 14px;font-size:14px;line-height:1.45;width:785px">{top}</div><svg width="{W}" height="{H}" font-family="Inter,Arial" style="display:block"><defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10z"/></marker></defs>{''.join(o)}</svg>''')
