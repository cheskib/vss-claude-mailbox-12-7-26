s=open("mk49.py").read(); exec(s[:s.index("\nh=css")])
num=lambda n:f'<span style="display:inline-block;width:30px;height:30px;border-radius:50%;background:#2f5d50;color:#fff;font-size:17px;line-height:30px;text-align:center;margin-right:10px">{n}</span>'
card='border:1px solid #e0ddd3;border-radius:14px;padding:18px 24px;background:#fff'
def bay(img,name,sub,on):
    return f'<div style="display:flex;gap:16px;align-items:center;margin-top:14px"><img src="bs/{img}.jpg" style="width:200px;border-radius:9px;border:4px solid {"#2f5d50" if on else "#e0ddd3"};display:block"><div style="font-size:17px;line-height:1.5">{rad(on)}<b>{name}</b><div style="{g};margin-left:31px">{sub}</div></div></div>'
h=css.replace('width:1300px','width:965px')+f'''</style><div style="background:#213c35;color:#fff;font-weight:700;font-size:22px;padding:15px 28px"><span style="background:#ffd45e;color:#1c1917;border-radius:8px;padding:4px 14px;margin-right:16px">Picture 54</span>Mock-up: what opens when you click 22, Create New Version</div>
<div style="background:#a9aaa8;padding:30px 34px"><div style="background:#fff;border-radius:16px;padding:24px 32px 28px">
<div style="font-size:16px;color:#57534e">Super admin: Bay Editor, Orlander's</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin:2px 0 2px"><div style="font-size:28px;font-weight:700">Create new version: Whiskey</div><span style="font-size:26px;color:#78716c">×</span></div>
<div style="{g};margin-bottom:18px">Everything here is for Whiskey only.</div>
<div style="display:flex;gap:18px;align-items:flex-start">
<div style="{card}"><h3 style="margin:0">{num(1)}Pick the bay</h3>{bay('whiskey','Whiskey 1','3 shelves',1)}{bay('vodka','Whiskey 2','3 shelves',0)}<div style="{g};margin-top:14px">Every bay in this version uses it.</div><a style="display:block;margin-top:8px;font-weight:600;font-size:17px">+ Add a bay style</a></div>
<div style="{card}"><h3 style="margin:0">{num(2)}How bottles go on the shelf</h3>
<div style="margin:14px 0 2px;font-weight:600;font-size:18px">{rad(0)}Use the Whiskey default</div><div style="{g};margin-left:31px">By size: 750 ml, 375 ml, 700 ml, 200 ml</div>
<div style="margin:12px 0 4px;font-weight:600;font-size:18px">{rad(1)}Do something different</div>
<div style="margin-left:31px"><div style="display:flex;gap:12px;margin:12px 0 12px"><span class="o on">By size</span><span class=o>By height</span></div><div style="{g};margin-bottom:6px">Move the sizes into the order you want.</div><table style="border-collapse:collapse;font-size:18px">{tr}</table><div style="border-top:1px solid #eceae2;padding:10px 0;{g}">Inside each size: by brand, A to Z</div>
<div style="background:#eef5f1;border-radius:9px;padding:10px 14px;font-weight:600;font-size:17px"><span style="display:inline-block;width:18px;height:18px;border-radius:5px;border:2px solid #a8a29e;background:#fff;margin-right:10px;vertical-align:-4px"></span>Set this as the default for Whiskey</div></div></div></div>
<div style="font-size:17px;color:#57534e;margin:18px 0 0"><b style="color:#b8402a">58 bottles set aside:</b> no price. <a style="font-weight:600">See them</a></div>{btn}</div></div>'''
open('p54.html','w').write(h)
