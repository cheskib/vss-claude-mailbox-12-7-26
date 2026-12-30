Q='<span class=qm>?</span>'
def tab(t,n=0,on=0): return f'<span class="t{" on" if on else ""}">{t}{f"<i>{n}</i>" if n else ""}</span>'
tabs=tab('Home')+tab('Shelves')+tab('POS / Inventory',12)+tab('Orders and sales',2)+tab('Messages',1)+tab('People')+tab('Store settings',0,1)
def s(a,b,c='g'): return f'<div class=sr><b>{a} {Q}</b><span><em class={c}>{b}</em></span><b class=op>Open ▾</b></div>'
sets=s('Store hours and holidays','Open until 9 PM')+s('Pickup','On')+s('Delivery','On')+s('Card payments','Connected')+s('Alerts and emails','2 people','n')+s('Logo and store text','Done')
open('p99.html','w').write(f'''<!doctype html><meta charset=utf8><style>*{{box-sizing:border-box}}
body{{margin:0;background:#f6f5f1;color:#1c1917;font:15px/1.45 Inter,Arial;width:1120px}}
.top{{background:#213c35;color:#fff;font-weight:700;font-size:19px;padding:14px 24px}}.top b{{background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:16px}}
.c{{background:#fff;border:1px solid #e0ddd3;border-radius:16px;margin:24px;padding:20px 28px 28px}}
h1{{font:700 29px Georgia,serif;margin:0}}.hd{{display:flex;justify-content:space-between;align-items:flex-end}}
em{{font-style:normal;border-radius:99px;padding:4px 12px;font-size:14px;white-space:nowrap}}.g{{background:#d3e5dc;color:#2f5d50}}.n{{background:#efe8e0;color:#57534e}}
.tb{{display:flex;gap:4px;border-bottom:3px solid #2f5d50;margin:18px 0 20px}}.t{{background:#efe8e0;color:#44403c;padding:9px 15px;border-radius:8px 8px 0 0;white-space:nowrap}}.t.on{{background:#2f5d50;color:#fff;font-weight:700}}.t i{{font-style:normal;background:#b8412a;color:#fff;border-radius:99px;font-size:12px;font-weight:700;padding:2px 7px;margin-left:6px}}
.bx{{border:1px solid #e0ddd3;border-radius:12px;padding:18px 20px}}h2{{font-size:18px;margin:0 0 6px}}
.qm{{display:inline-block;background:#dfe8e3;color:#2f5d50;border-radius:50%;width:18px;height:18px;font-size:12px;text-align:center;line-height:18px;margin-left:3px}}
.r{{display:flex;align-items:center;gap:12px;padding:13px 0;border-top:1px solid #ece9e1}}.r>b{{width:150px;flex:none;white-space:nowrap;font-size:16px}}
.bt{{border:2px solid #2f5d50;color:#2f5d50;border-radius:8px;padding:7px 15px;font-weight:700;margin-left:auto}}.red{{border-color:#b8412a;color:#b8412a}}
.v{{background:#f3f8f5;border:1px solid #cfe0d7;border-radius:10px;padding:14px 16px;margin-bottom:14px}}.in{{background:#fff;border:1px solid #cfc9bc;border-radius:8px;padding:8px 12px;display:inline-block;margin-top:3px}}
.mu{{color:#6f6a63}}.sr{{display:grid;grid-template-columns:215px 1fr 62px;gap:12px;align-items:center;border-top:1px solid #ece9e1;padding:10px 0;font-size:15px}}.sr>b:first-child{{white-space:nowrap}}.sr>span{{text-align:left}}.op{{color:#2f5d50;white-space:nowrap}}
.no{{background:#fff8e3;border:1px solid #e3c878;border-radius:8px;padding:10px 13px;margin-top:4px;font-weight:600}}</style>
<div class=top><b>Picture 99</b>The store's screen: Store settings tab, with Vacation mode open</div>
<div class=c><div style="text-align:right" class=mu>Powered by <b style="color:#2f5d50">VSS</b></div><div class=hd><h1>STORE DASHBOARD: Main Street Wines</h1><em class=g>Store: On</em></div><div class=tb>{tabs}</div>
<div style="display:flex;gap:16px;align-items:flex-start"><div class=bx style="width:530px;flex:none"><h2>Going away, or closing?</h2>
<div class=r><b>Vacation mode {Q}</b><em class=n>Off</em><span class=mu>Orders keep coming</span><b class=op style="margin-left:auto;width:auto">Hide ▴</b></div>
<div class=v><b>1. When will you be away?</b><div style="display:flex;gap:10px;align-items:center;margin-top:4px"><span class=in>Monday, July 5</span> to <span class=in>Monday, July 12</span></div>
<div style="margin-top:17px"><b>2. This notice will show on your website:</b><div class=no>We're away July 5 to 12. You can still order, and pick up before July 5 or from July 13.</div></div>
<div style="margin-top:17px"><b>3. What day should the notice go up?</b><div style="display:flex;gap:10px;align-items:center;margin-top:4px"><span class=in>Wednesday, June 30</span><span class=mu style="font-size:14px">So shoppers know before you leave.</span></div></div>
<div style="display:flex;gap:18px;align-items:center;margin-top:16px"><span style="background:#2f5d50;color:#fff;font-weight:700;border-radius:8px;padding:10px 20px">Turn on Vacation mode</span><b style="color:#2f5d50">Cancel</b></div>
<div class=mu style="margin-top:10px;font-size:14px">The notice comes down by itself on July 13.</div></div>
<div class=r><b>Close the store {Q}</b><em class=g>Open now</em><span class=mu style="white-space:nowrap">Stops new orders</span><span class="bt red" style="white-space:nowrap">Close</span></div></div>
<div class=bx style="flex:1;padding:18px 16px"><h2>Settings</h2>{sets}</div></div></div>''')
