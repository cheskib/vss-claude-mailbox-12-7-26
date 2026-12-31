import re
def f(l,v='',na=None,hint='',bad=False,note=''):
    n=''
    if na is not None: n=f'<label class=na><input type=checkbox {"checked" if na else ""}> N/A</label>'
    val='N/A' if na else v
    c=' bad' if bad else (' off' if na else '')
    return f'<div class=f><div class=l>{l}</div><div class=r><div class="i{c}">{val or "&nbsp;"}</div>{n}</div>{f"<div class=h>{hint}</div>" if hint else ""}{"<div class=e>Still needs an answer."+note+"</div>" if bad else ""}</div>'
steps=[('1. Login','d'),('2. Store','d'),('3. Your team','d'),('4. Categories','d'),('5. POS','d'),('6. Getting ready','c'),('7. Terms','')]
bar=''.join(f'<span class="s {k}">{t}</span>' for t,k in steps)

T='<span class=ft>From our call</span>'
def bx(l,v,w,t=True): return f'<div style="width:{w}px"><div class=l>{l}{" "+T if t else ""}</div><div class=i>{v or "&nbsp;"}</div></div>'
def pk(l,L,v,t=True): return f'<div class=qq><div class=l>{l}{" "+T if t else ""}</div>'+''.join(f'<label style="margin-right:24px"><input type=radio {"checked" if x==v else ""}> {x}</label>' for x in L)+'</div>'
def rw(*a): return '<div class=rr>'+''.join(a)+'</div>'
def ch(L,on): return ''.join(f'<label class=ck><input type=checkbox {"checked" if x in on else ""}> {x}</label>' for x in L)
flds='<div class=qq><div class=l>What does your POS keep for each item? Check all that apply. '+T+'</div><div class=cks>'+ch(["Item number","UPC","Name","Price","Size","Department or category","Brand","Long name","Active or not","Taxable","Tax rate","Quantity on hand","Units per case","Cost","Shipping weight"],["Item number","UPC","Name","Price","Size","Department or category","Active or not","Taxable","Quantity on hand"])+'</div><div class=h>We need item number, UPC, name and price to open your store. Not sure? Your POS contact can tell you.</div></div>'
def ta(l,v): return f'<div class=qq><div class=l>{l} {T}</div><div class=i style="height:auto;width:700px;padding:11px 14px;line-height:1.5;white-space:normal">{v}</div></div>'
def cl(L,on): return ''.join(f'<label style="margin-right:24px"><input type=checkbox {"checked" if x in on else ""}> {x}</label>' for x in L)
def wb(t,c): return f'<div style="border:1px solid {"#2f5d50" if c else "#d6d3d1"};background:{"#f1f7f3" if c else "#fff"};border-radius:8px;padding:12px 16px;margin-bottom:9px;line-height:1.6"><input type=radio {"checked" if c else ""}> {t}</div>'
B='<h2>What you want from us</h2>'
B+=rw(bx('When would you like to be live?','March 1, 2027',260))
B+=ta('What would you like VSS to do for you?','A website that shows our real shelves.')
B+=ta('Any challenges or concerns we should know about?','Worried about keeping prices up to date.')+'<label style="display:block;margin:-8px 0 14px"><input type=checkbox> N/A, nothing right now</label>'
B+='<h2>What you offer online</h2><div class=qq>'+cl(['Pickup at the store','Local delivery','Shipping (UPS, FedEx, etc.)'],['Pickup at the store'])+'</div>'
B+='<h2>Sales tax</h2>'+rw(bx('Sales tax rate at your store','8.375 %',260,False))+'<div class=h>Add your county and city part, so it matches what you charge in the store.</div>'
B+='<h2>Your logo</h2><div style="border:2px dashed #d6d3d1;background:#fbfaf7;border-radius:12px;padding:22px;text-align:center;color:#57534e;margin-bottom:10px">Drop your logo here, or click to choose a file<div class=h>PNG with a clear background, at least 1000 pixels wide</div></div><label><input type=checkbox> N/A, we don\'t have a logo</label>'
B+='<h2>Your web address with us</h2>'+wb('<b>In addition to my website.</b> Keep mainstreetwines.example as it is, and add the VSS store at shop.mainstreetwines.example',1)+wb('<b>As my website.</b> mainstreetwines.example becomes the VSS store.',0)+wb("<b>I don't have a website.</b> Use mainstreetwines.vsstechnology.com, or one you pick.",0)
open('p111.html','w').write(f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;background:#f8f6f2;color:#2c2c2a;font:15px Inter,Arial;width:1000px}}
.top{{background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px}}.top b{{background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px}}
.w{{padding:26px 50px 40px}}.k{{color:#7a5a3a;font-weight:600;font-size:14px;margin-bottom:12px}}
.c{{background:#fff;border:1px solid #e7e5e4;border-radius:16px;padding:28px 32px}}
.bar{{display:flex;gap:8px;margin-bottom:22px}}.s{{flex:1;text-align:center;border-radius:6px;padding:7px 2px;font-size:13px;background:#efe7df;color:#78716c;white-space:nowrap}}.s.d{{background:#d3e4dc;color:#2f5d50}}.s.c{{background:#2f5d50;color:#fff;padding:7px 2px;border:0;border-radius:6px}}
h1{{font:600 30px Georgia,serif;margin:0 0 6px}}.sub{{color:#57534e;margin-bottom:18px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:16px 22px}}.full{{grid-column:1/3}}
.l{{color:#57534e;margin-bottom:5px}}.r{{display:flex;align-items:center;gap:12px}}.i{{flex:1;border:1px solid #d6d3d1;border-radius:8px;padding:10px 12px}}.i.off{{background:#f5f5f4;color:#78716c}}.i.bad{{border:2px solid #b91c1c}}
.na{{white-space:nowrap}}.h{{color:#78716c;font-size:13px;margin-top:4px}}.e{{color:#b91c1c;font-size:14px;margin-top:4px;font-weight:600}}
.dr{{display:flex;align-items:center;gap:12px;margin-bottom:7px}}.dr b{{width:95px;font-weight:600}}.tm{{border:1px solid #d6d3d1;border-radius:8px;padding:8px 11px;width:104px}}.tm.off{{background:#f5f5f4}}.cp{{color:#2f5d50;text-decoration:underline;font-size:14px;margin-left:6px}}.hb{{border:1px solid #e7e5e4;border-radius:10px;padding:14px 16px;width:740px}}.hr{{display:flex;align-items:center;border-top:1px solid #eee9e4;padding:6px 0}}.hr b{{width:265px;font-weight:600}}.db{{border:1px solid #d6d3d1;border-radius:7px;padding:5px 9px;width:96px;font-size:14px;white-space:nowrap}}.tt{{margin:0 9px}}.tg{{margin-left:18px}}.tg i{{font-style:normal;display:inline-block;border:1px solid #d6d3d1;padding:4px 13px;font-size:14px;color:#78716c}}.tg i:first-child{{border-radius:7px 0 0 7px}}.tg i:last-child{{border-radius:0 7px 7px 0;border-left:0}}.tg .on{{background:#fbe9e7;color:#b91c1c;font-weight:600}}.tg .gn{{background:#d3e4dc;color:#2f5d50;font-weight:600}}table{{border-collapse:collapse;border:1px solid #e7e5e4}}td{{border-top:1px solid #e7e5e4;padding:7px 14px}}td:first-child{{color:#57534e}}input{{accent-color:#2f5d50;width:16px;height:16px;vertical-align:-3px}}
.p{{background:#fef2f2;color:#991b1b;border-radius:8px;padding:12px 16px;margin-top:20px}}.p u{{font-weight:600}}
.n{{display:flex;justify-content:space-between;align-items:center;margin-top:18px}}.b{{background:#2f5d50;color:#fff;border-radius:8px;padding:11px 26px;font-weight:600}}

h2{{font-size:18px;margin:26px 0 12px;border-top:1px solid #e7e5e4;padding-top:20px;color:#2f5d50}}.rr{{display:flex;gap:18px;margin-bottom:15px}}.rr .i{{flex:none}}.qq{{margin-bottom:17px}}.l{{white-space:nowrap}}
.ft{{background:#e0f2fe;color:#075985;font-size:12px;border-radius:4px;padding:2px 7px;margin-left:5px}}.cks{{display:grid;grid-template-columns:190px 230px 180px 190px;gap:9px 4px;margin:4px 0 7px}}.pm{{background:#fbfaf7;border:1px solid #e7e5e4;border-radius:8px;padding:14px 16px;line-height:1.5;margin-bottom:15px}}
.nb{{background:#f1f7f3;border-radius:8px;padding:12px 16px;color:#2f5d50}}</style><div class=top><b>Picture 111</b>The store's screen: NEW STORE APPLICATION, step 6</div><div class=w><div class=k>VSS · Store sign-up</div><div class=c><div class=bar>{bar}</div>
<h1>Getting ready to go live</h1><div class=sub style="margin-bottom:8px">Please answer every question. If one doesn't apply to you, check N/A.</div>
<div class=nb>Answers marked {T} are what you told us. Please check each one, and change anything that isn't right.</div>{B}
<div class=n><span style="color:#57534e">Back</span><span class=b>Next</span></div><div style="text-align:right;color:#78716c;font-size:13px;margin-top:14px">Your answers are saved as you go.</div></div></div>''')
