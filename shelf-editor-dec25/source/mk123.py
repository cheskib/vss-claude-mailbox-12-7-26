import random
random.seed(4)
def shelf(cols):
    s='<svg viewBox="0 0 230 172" width=230 height=172><rect width=230 height=172 rx=6 fill="#6b4a32"/>'
    for r in range(3):
        y=6+r*55; s+=f'<rect x=6 y={y} width=218 height=48 fill="#3f2b1d"/><rect x=6 y={y+48} width=218 height=5 fill="#a87b54"/>'
        for i in range(12):
            x=11+i*17.6; c=cols[(i//2+r)%len(cols)]
            s+=f'<rect x={x+4} y={y+7} width=5 height=14 fill="{c}"/><rect x={x} y={y+18} width=13 height=30 rx=3 fill="{c}"/><rect x={x+1} y={y+29} width=11 height=11 fill="#f3ead8"/>'
    return s+'</svg>'
q='<span class=q>?</span>'
def aisle(n,name,cols,v,mgr,last,up,dn):
    labs=[('Products','#1c1917'),('Ready to sell','#1c1917'),('On a shelf','#2f5d50'),('Waiting for a shelf','#b8402a'),('New, VSS is adding','#7a5634')]
    nums=''.join(f'<div><b style="color:{c}">{x}</b><p>{l}{q}</p></div>' for x,(l,c) in zip(v,labs))
    return f'''<div class=a><div class=mv><i style="color:{'#2f5d50' if up else '#c9d6cf'}">▲</i><b>{n}</b><i style="color:{'#2f5d50' if dn else '#c9d6cf'}">▼</i></div>{shelf(cols)}<div><div class=nm>{name}</div><div class=nums>{nums}</div><div class=mg>Category manager: {mgr} · Last change: {last}</div><div class=bt><span>Arrange bottles</span><span>Change shelf picture</span><span>Hide aisle</span>{q}</div></div></div>'''
def bay(t,rows): return f'<div class=y><h4>{t}<span>Open this bay</span></h4>'+''.join(f'<div><b>{n}</b><p>{w}{m}</p></div>' for n,w,m in rows)+'</div>'
tabs=[('Home',0),('Shelves',4),('POS / Inventory',3),('Orders and sales',2),('Messages',2),('People',0),('Store settings',0)]
T=''.join(f'<span class="{"on" if t=="Shelves" else ""}">{t}{f"<em>{n}</em>" if n else ""}</span>' for t,n in tabs)
open('p123.html','w').write(f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;width:1200px;background:#f7f6f2;font:16px/1.5 Geist,Inter,Arial;color:#1c1917}}
.top{{background:#223c34;color:#fff;font-weight:700;font-size:20px;padding:13px 24px}}.top b{{background:#ffd25a;color:#1e1c19;border-radius:8px;padding:5px 14px;margin-right:18px}}
.cr{{padding:9px 40px;border-bottom:1px solid #dedcd2;font-size:15px}}.cr u{{color:#2f5d50;text-decoration:none}}
.w{{margin:24px 40px 30px;background:#fff;border:1px solid #dedcd2;border-radius:18px;padding:22px 30px 26px}}
.h{{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:20px}}.h h1{{font:700 32px/1.2 Georgia,serif;margin:0}}.h div{{text-align:right;font-size:15px}}.h .o{{display:inline-block;background:#d6e6de;color:#2f5d50;border-radius:99px;padding:1px 12px;margin-top:6px}}
.tabs{{border-bottom:3px solid #2f5d50;display:flex;gap:4px;margin-bottom:22px}}.tabs span{{background:#efe8e0;border-radius:10px 10px 0 0;padding:8px 17px;color:#57534e;white-space:nowrap}}.tabs .on{{background:#2f5d50;color:#fff;font-weight:700}}em{{font-style:normal;background:#b8402a;color:#fff;border-radius:99px;font-size:13px;font-weight:700;padding:2px 8px;margin-left:7px}}
.n{{border:1px solid #e5c9bf;background:#fdf6f3;border-radius:14px;width:max-content;padding:6px 22px;margin-bottom:20px}}.n div{{display:flex;align-items:center;padding:7px 0;font-size:17px}}.n div+div{{border-top:1px solid #f0ded7}}.n b{{color:#b8402a;font-size:21px;width:34px}}.n s{{text-decoration:none;width:330px}}.n u{{color:#2f5d50;font-weight:600;text-decoration:none}}
.p{{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px}}.p b{{font-size:17px}}.sel{{border:2px solid #2f5d50;border-radius:8px;padding:7px 14px;margin-left:12px;display:inline-block;width:180px}}.sel i{{float:right;font-style:normal;font-size:12px;margin-top:3px}}.sm{{border:1px solid #e0ddd3;background:#faf8f5;border-radius:14px;padding:10px 20px;font-weight:700;font-size:18px}}.sm i{{font-style:normal;color:#2f5d50;font-size:14px;margin-left:16px}}
.l{{border:1px solid #e0ddd3;border-radius:14px;padding:12px 24px}}.l h3{{margin:0;font-size:19px;border-bottom:1px solid #eceae2;padding-bottom:8px}}
.a{{display:flex;gap:20px;align-items:center;padding:18px 0;border-bottom:1px solid #eceae2}}.mv{{text-align:center;width:22px}}.mv i{{display:block;font-style:normal;font-size:17px}}.mv b{{color:#7a5634;font-size:20px}}
.nm{{font-size:20px;font-weight:700}}.nums{{display:flex;gap:20px;margin:4px 0 8px}}.nums b{{font-size:22px;line-height:1.2}}.nums p{{margin:0;font-size:14px;color:#6f6a63;white-space:nowrap}}.q{{background:#dfeae5;color:#2f5d50;border-radius:99px;font-size:12px;font-weight:700;padding:1px 6px;margin-left:6px}}
.mg{{font-size:15px;color:#6f6a63}}.bt{{margin-top:10px}}.bt span:not(.q){{border:1px solid #d9d4c8;border-radius:8px;padding:5px 11px;font-size:15px;font-weight:600;margin-right:8px}}.lk{{color:#2f5d50;font-size:15px;padding-top:12px}}.bk{{color:#2f5d50;font-weight:600;font-size:15px}}h2{{font-size:22px;margin:8px 0 4px}}.x{{color:#57534e;margin-bottom:18px}}.y{{border:1px solid #e0ddd3;border-radius:14px;padding:14px 22px 8px;margin-bottom:16px;width:520px}}.y h4{{margin:0 0 6px;font-size:18px;display:flex;align-items:center;justify-content:space-between}}.y h4 span{{background:#2f5d50;color:#fff;border-radius:8px;padding:6px 14px;font-size:15px}}.y div{{border-top:1px solid #eceae2;padding:8px 0}}.y p{{margin:0;font-size:14.5px;color:#6f6a63}}</style>
<div class=top><b>Picture 123</b>The store's screen: Shelves, bottles that need to come off</div><div class=cr><u>Store dashboard</u> · Customer: <b>Harbor Wine &amp; Spirits</b> · <u>Shelves</u> · <b>Take off</b></div>
<div class=w><div class=h><h1>STORE DASHBOARD: Harbor Wine &amp; Spirits</h1><div>Powered by <b style="color:#2f5d50">VSS</b><br><span class=o>Store: On</span></div></div><div class=tabs>{T}</div>
<div class=bk>‹ Back to Shelves</div><h2>2 bottles need to come off your shelves</h2><div class=x>Shoppers still see these bottles, but can't buy them.<br>Open the bay, remove the bottles, then refresh the bay.</div>
{bay('Wine, Bay 1',[('Dockside Merlot','Turned off by you',', also on Bay 3')])}{bay('Wine, Bay 3',[('Dockside Merlot','Turned off by you',', also on Bay 1'),('Pier Rosé','Turned off in your POS','')])}</div>''')
