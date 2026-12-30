from html import escape as e
W=870
L=[ # y,id,title,lines
('1','Start: a store has to stop taking orders',['Example: Main Street closes for a week in July']),
('2','Is VSS the one turning it off?',['Example: a license problem']),
('3','The owner opens Store settings',['Only the owner can turn the store off']),
('4','Is it a vacation, with dates?',['Or just off, for now']),
('5','The owner sets the dates',['First day closed, and the day it opens again','No pickup or delivery on those days','It turns off by itself on the first day']),
('6','The store is off',['Shoppers can look around, but can\'t order','A line on the store says it\'s closed','For a vacation, it also says when it opens','Their carts are kept']),
('7','Orders already placed stay open',['The owner sees how many before turning it off','The store finishes them, or cancels them']),
('8','Did VSS turn it off?',[]),
('9','The store turns back on',['Vacation: by itself on the day it opens again,','or sooner, if the owner turns it on','Just off: when the owner turns it on']),
('10','Shoppers can order again',['The line on the store goes away'])]
R={'2':('2A','VSS turns it off, right away',['The owner gets a message with the reason']),
'4':('4A','The owner clicks Turn off',['Off right away, until the owner turns it on']),
'8':('8A','Only VSS can turn it back on',['Even if a vacation ends in the meantime'])}
LX,LW,RX,RW=40,350,510,320
o=[];y=30;pos={};GAP=42
def box(x,y,w,i,t,ls,f='#edf3ef'):
  h=34+17*len(ls)+(6 if ls else 4)
  o.append(f'<rect x={x} y={y} width={w} height={h} fill="{f}" stroke="#2f5d50"/><text x={x+11} y={y+22} font-weight=700 font-size=14.5>113.{i} {e(t)}</text>')
  for k,l in enumerate(ls): o.append(f'<text x={x+11} y={y+41+17*k} font-size=13>{e(l)}</text>')
  return h
def ln(p,arrow=True): o.append(f'<polyline points="{p}" fill=none stroke="#222" stroke-width="1.3" marker-end="url(#a)"></polyline>')
def tx(x,y,t): o.append(f'<text x={x} y={y} font-size=13>{t}</text>')
for i,t,ls in L:
  h=box(LX,y,LW,i,t,ls);pos[i]=(y,h)
  if i in R:
    a,b,c=R[i]; rh=box(RX,y,RW,a,b,c);pos[a]=(y,rh); ln(f'{LX+LW},{y+22} {RX},{y+22}'); tx(435,y+16,'No' if i=='4' else 'Yes')
  y+=h
  ln(f'{LX+LW/2},{y} {LX+LW/2},{y+GAP}')
  if i in R: tx(LX+LW/2+12,y+25,'Yes' if i=='4' else 'No')
  y+=GAP
h=box(LX,y,RX+RW-LX,'99','Objective: a store can close and open again without calling VSS',['Nobody orders from a store that\'s closed.'],'#dcebe3');H=y+h+30
y6,_=pos['6']
def join(a,yt,xr):
  ya,ha=pos[a]; ln(f'{RX+RW},{ya+22} {xr},{ya+22} {xr},{yt} {LX+LW},{yt}')
join('2A',y6+58,852)
ya,ha=pos['4A']; ln(f'{RX+RW/2},{ya+ha} {RX+RW/2},{y6+30} {LX+LW},{y6+30}')
ya,ha=pos['8A']; y10=pos['10'][0]; ln(f'{RX+RW/2},{ya+ha} {RX+RW/2},{y10+24} {LX+LW},{y10+24}')
svg=''.join(o)
open('p92.html','w').write(f'''<!doctype html><meta charset=utf8><style>body{{margin:0;width:{W}px;font-family:Inter,Arial}}</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px"><span style="background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px">Picture 92</span>Workflow 113: A store turns off, or goes on vacation</div><div style="margin:18px 40px 0;border:1px solid #b7791f;background:#fff8e3;padding:5px 16px 14px;font-size:14px;line-height:1.45;width:756px"><div style="margin-top:9px"><b>Situation</b><br>1. Main Street's website is live, and shoppers order from it every day.<br>2. The owner is going away for a week in July, and the store will be closed.<br>3. Nobody will be there to fill orders.</div><div style="margin-top:9px"><b>Objective</b><br>No orders come in while the store is closed, and it opens again by itself.</div><div style="margin-top:9px"><b>Before this</b><br>The store is live and taking orders.</div><div style="margin-top:9px"><b>After this</b><br>Shoppers order again, the same as before.</div></div><svg width={W} height={H} font-family="Inter,Arial" style="display:block"><defs><marker id=a viewBox="0 0 10 10" refX=10 refY=5 markerWidth=8 markerHeight=8 orient=auto><path d="M0,0 L10,5 L0,10z"/></marker></defs>{svg}</svg>''')
