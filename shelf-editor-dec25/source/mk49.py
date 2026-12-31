s=open('mk48.py').read(); pre=s[:s.index("h=css")]; exec(pre)
rad=lambda on:'<span style="display:inline-block;width:20px;height:20px;border-radius:50%;border:'+('6px solid #2f5d50' if on else '2px solid #a8a29e')+';margin-right:10px;vertical-align:-4px"></span>'
st='border:1px solid #e0ddd3;border-radius:14px;padding:18px 24px;background:#fff;width:470px'
g='color:#57534e;font-size:16px'
btn='<div style="margin-top:16px;display:flex;gap:12px"><span style="background:#2f5d50;color:#fff;border-radius:9px;padding:11px 20px;font-weight:600">Put 34 bottles on the shelves</span><span class=o style="font-size:17px">Cancel</span></div>'
h=css.replace('width:1300px','width:1090px')+f'''</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:22px;padding:15px 28px"><span style="background:#ffd45e;color:#1c1917;border-radius:8px;padding:4px 14px;margin-right:16px">Picture 49</span>Number 27: the order, with a default (suggestion)</div>
<div style="padding:26px 34px 34px;display:flex;gap:40px;align-items:flex-start">
<div><div style="font-size:19px;font-weight:700;margin-bottom:12px">A. You already have a default</div><div style="{st}"><h3>How bottles go on the shelf</h3>
<div style="margin:12px 0 2px;font-weight:600;font-size:18px">{rad(1)}Use the Whiskey default</div><div style="{g};margin-left:31px">By size: 750 ml, 700 ml, 375 ml, 200 ml<br>Inside each size: by brand, A to Z</div>
<div style="margin:16px 0 4px;font-weight:600;font-size:18px">{rad(0)}Do something different</div>{btn}</div></div>
<div><div style="font-size:19px;font-weight:700;margin-bottom:12px">B. No default yet, or you want it different</div><div style="{st}"><h3>How bottles go on the shelf</h3>
<div style="display:flex;gap:12px;margin:12px 0 14px"><span class="o on">By size</span><span class=o>By height</span></div><div style="{g};margin-bottom:6px">Move the sizes into the order you want.</div><table style="border-collapse:collapse;font-size:18px">{tr}</table><div style="border-top:1px solid #eceae2;padding:10px 0;{g}">Inside each size: by brand, A to Z</div>
<div style="background:#eef5f1;border-radius:9px;padding:10px 14px;font-weight:600;font-size:18px"><span style="display:inline-block;width:20px;height:20px;border-radius:5px;background:#2f5d50;color:#fff;font-size:15px;line-height:20px;text-align:center;margin-right:10px">✓</span>Set this as the default for Whiskey</div>{btn}</div></div></div>'''
open('p49.html','w').write(h)
