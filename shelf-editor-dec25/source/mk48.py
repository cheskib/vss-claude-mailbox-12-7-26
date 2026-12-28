import re
s=open('p38.html').read(); css=s[:s.index('</style>')]
rows=[('750 ml',24),('700 ml',4),('375 ml',5),('200 ml',1)]
assert sum(n for _,n in rows)==34
tr=''.join(f'<tr><td style="padding-right:18px"><span style="color:{"#d3dcd7" if i==0 else "#2f5d50"}">▲</span> <span style="color:{"#d3dcd7" if i==3 else "#2f5d50"}">▼</span></td><td style="padding-right:14px;color:#7a5634;font-weight:700">{i+1}</td><td style="padding-right:50px;font-weight:600">{a}</td><td style="color:#57534e;text-align:right">{n} bottle{"s" if n>1 else ""}</td></tr>' for i,(a,n) in enumerate(rows))
h=css.replace('width:1300px','width:900px')+'''</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:22px;padding:15px 28px"><span style="background:#ffd45e;color:#1c1917;border-radius:8px;padding:4px 14px;margin-right:16px">Picture 48</span>Number 27: the Create New Version box (suggestion)</div>
<div style="background:#a9aaa8;padding:34px 40px"><div style="background:#fff;border-radius:16px;padding:26px 34px 26px">
<div style="font-size:16px;color:#57534e">Super admin: Bay Editor, Orlander's</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin:2px 0 18px"><div style="font-size:28px;font-weight:700">Create new version: Whiskey</div><span style="font-size:26px;color:#78716c">×</span></div>
<div style="display:flex;gap:18px;align-items:flex-start">
<div class=st><h3>The Whiskey shelves</h3><img src="bs/whiskey.jpg" style="width:330px;border-radius:8px;display:block"><div style="margin-top:12px"><b>3 shelves in each bay</b></div><div style="color:#57534e;font-size:16px">Every Whiskey bay uses this style.</div></div>
<div class=st><h3>How bottles go on the shelf</h3><div style="display:flex;gap:12px;margin:12px 0 14px"><span class="o on">By size</span><span class=o>By height</span></div><div style="color:#57534e;font-size:16px;margin-bottom:6px">Move the sizes into the order you want.</div><table style="border-collapse:collapse;font-size:18px">'''+tr+'''</table><div style="border-top:1px solid #eceae2;padding-top:10px;font-size:16px;color:#57534e">Inside each size: by brand, A to Z</div></div></div>
<div style="font-size:16px;color:#57534e;margin:2px 0 16px"><b style="color:#b8402a">58 bottles</b> have no price yet, so they stay off the shelf. <a style="font-weight:600">See them</a></div>
<div style="display:flex;gap:12px"><span style="background:#2f5d50;color:#fff;border-radius:9px;padding:11px 22px;font-weight:600">Put 34 bottles on the shelves</span><span class=o style="font-size:17px">Cancel</span></div></div></div>'''
open('p48.html','w').write(h)
