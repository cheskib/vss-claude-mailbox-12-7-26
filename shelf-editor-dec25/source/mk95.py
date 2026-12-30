from html import escape as e
LX,LW,RX,RW=30,372,508,340;W=900;GAP=40
L=[('1','Start: the owner will be away',['The owner opens Store settings','Somebody else running it? Nothing to do']),
('2','Does the owner want to keep taking orders?',['Yes: Vacation mode','No: Close the store']),
('3','The owner turns on Vacation mode',['Puts in the dates, July 5 to July 12','The website stays on']),
('4','The notice goes up 5 days before',['"We\'re away July 5 to 12. You can still order,','and pick up before July 5 or from July 13."','The owner can change the 5 days']),
('5','Shoppers keep ordering',['Pickup before July 5, or from July 13 on','The store has time to fill the early ones']),
('6','The card is checked at checkout',['Bad card? They need another card to order','Pickup before July 5: the total is held','Pickup from July 13: the card is saved,','nothing is held or charged yet']),
('7','The store is open again',['Vacation mode: by itself, on July 13','Closed: when the owner turns it back on']),
('8','Does the shopper still want the order?',['The store follows up, and sets the pickup']),
('9','The store packs it and charges the card',['Only what\'s in the bag']),
('10','Did the charge go through?',[]),
('11','The shopper picks it up',['ID check, like any order'])]
R={'2':('2A','The owner closes the store, by hand',['It shows how many orders are still open','Shoppers can look, but can\'t order','The notice: "We\'re closed until July 13."'],'No'),
'8':('8A','The store cancels it',['Nothing was charged'],'No'),
'10':('10A','The shopper gets a link to pay',['They use another card','The order waits until it\'s paid'],'No')}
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
  pos[i]=(y,h);y2=y+(bh if i=='2' else h)+GAP
  ln(f'{LX+LW/2},{y+h} {LX+LW/2},{y2}')
  if i in R: tx(LX+LW/2+12,y+h+24,'Yes')
  y=y2
h=box(LX,y,RX+RW-LX,'99','Objective: shoppers knew the store was away, and when it was back',['The owner did it alone, without calling VSS.'],'#dcebe3');H=y+h+26
yr,hr=pos['2A'];t=pos['7'][0]+30; ln(f'{RX+RW/2},{yr+hr} {RX+RW/2},{t} {LX+LW},{t}')
yr,hr=pos['10A'];t=pos['11'][0]+30; ln(f'{RX+RW/2},{yr+hr} {RX+RW/2},{t} {LX+LW},{t}'); tx(RX+RW/2-46,t-9,'Paid')
top=''.join(f'<div style="margin-top:9px"><b>{a}</b><br>{b}</div>' for a,b in [
('Situation','1. Main Street\'s website is live, and shoppers order from it day and night.<br>2. The owner is going on vacation, July 5 to July 12.<br>3. Nobody will be in the store until July 13.'),
('Objective','Shoppers know the store is away, and when it\'s back. The owner decides if orders keep coming.'),
('Before this','The store is live, and its hours are set (Workflow 83).'),
('After this','The store is open, the same as before.')])
open('p95.html','w').write(f'''<!doctype html><meta charset=utf8><style>body{{margin:0;width:{W}px;font-family:Inter,Arial}}</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px"><span style="background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px">Picture 95</span>Workflow 113: A store goes on vacation, or closes</div><div style="margin:18px 30px 6px;border:1px solid #b7791f;background:#fff8e3;padding:5px 16px 14px;font-size:14px;line-height:1.45;width:785px">{top}</div><svg width="{W}" height="{H}" font-family="Inter,Arial" style="display:block"><defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10z"/></marker></defs>{''.join(o)}</svg>''')
