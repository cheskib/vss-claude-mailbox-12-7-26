C=[('Wine',7),('Whiskey',9),('Bourbon',0),('Scotch',0),('Vodka',2),('Tequila &amp; Mezcal',5),('Rum',0),('Gin',0),('Liqueurs &amp; Cordials',2),('Brandy &amp; Cognac',1),('Sake &amp; Soju',0),('Ready-to-Drink Cocktails',0),('Grape Juice',0)]
who={'Wine':'S'}
def ck(t,on=True,s=''): return f'<label style="{s}"><input type=checkbox {"checked" if on else ""}> {t}</label>'
def pills(n):
    a,b=('','on') if n in who else ('on','')
    return f'<span class="p {a}">David Klein</span><span class="p {b}">Sarah Klein</span>'
def row(n,k):
    on=n!='Grape Juice'
    r=f'<div class=r><b class="{"" if on else "g"}">{ck(n,on)}</b>'+(f'<span class=who>{pills(n)}</span>' if on else '<span class="who g">We don\'t sell this</span>')
    lab='Add a subcategory' if k==0 else (f'Hide subcategories ▴' if n=='Wine' else f'{k} subcategor{"y" if k==1 else "ies"} ▾')
    r+=(f'<span class=lk>{lab}</span>' if on else '')+'</div>'
    if n=='Wine':
        r+='<div class=sub>'+ck('Red Wine')+'<div class=s3>'+ck('Port')+ck('Sweet Vermouth (Rosso)')+ck('Marsala Rubino',False)+'</div>'+ck('White Wine')+'<div class=s3>'+ck('Dry Vermouth')+ck('Bianco Vermouth')+ck('Sherry')+ck('Marsala Oro &amp; Ambra',False)+'</div>'+''.join(ck(x) for x in ['Rosé','Moscato','Concord Wine','Sparkling','Canned Wine'])
        r+='<div class=new>Orange Wine <span>New, VSS will review it</span> <u>Remove</u></div>'
        r+='<div class=add><div class=i>Rose wine</div><span class=o>Add</span></div><div class=hint>We already have <b>Rosé</b> under Wine. <u>Use Rosé</u></div></div>'
    return r
steps=[('1. Login','d'),('2. Store','d'),('3. Your team','d'),('4. Categories','now'),('5. POS',''),('6. Getting ready',''),('7. Terms','')]
bar=''.join(f'<span class="s {k}">{t}</span>' for t,k in steps)
open('p121.html','w').write(f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;background:#f8f6f2;color:#2c2c2a;font:16px/1.5 Inter,Arial;width:1000px}}input{{accent-color:#2f5d50;width:16px;height:16px;vertical-align:-2px;margin-right:5px}}
.top{{background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:12px 22px}}.top b{{background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px}}
.w{{margin:28px 60px}}.h1{{font-size:36px;font-weight:800;color:#2f5d50;line-height:1.15}}.h2{{font:700 25px Georgia,serif;margin:5px 0 7px}}.c{{background:#fff;border:1px solid #e7e5e4;border-radius:16px;padding:28px 32px;margin-top:18px}}
.bar{{display:flex;gap:7px;margin-bottom:22px}}.s{{flex:auto;text-align:center;font-size:13.5px;border-radius:6px;padding:6px 8px;background:#efe6df;color:#78716c}}.s.d{{background:#d3e4dc;color:#2f5d50}}.s.now{{background:#2f5d50;color:#fff}}
h1{{font:700 28px Georgia,serif;margin:0 0 6px}}.m{{color:#57534e;margin-bottom:16px}}.box{{border:1px solid #e7e5e4;border-radius:12px;overflow:hidden}}.r{{display:flex;align-items:center;padding:11px 18px;border-top:1px solid #eeecea}}.r:first-child{{border:0}}.r>b{{width:255px;font-weight:600}}
.who{{width:270px}}.p{{border:1px solid #d6d3d1;border-radius:99px;padding:3px 12px;font-size:14px;margin-right:7px}}.p.on{{background:#2f5d50;color:#fff;border-color:#2f5d50}}.g{{color:#a8a29e}}.lk{{color:#2f5d50;font-weight:600;font-size:15px}}
.sub{{background:#f7faf8;padding:12px 18px 16px 46px}}.sub>label{{display:block;margin:4px 0}}.s3{{margin:2px 0 6px 28px;font-size:15px;color:#57534e}}.s3 label{{margin-right:20px}}
.new{{display:inline-block;background:#fff7e6;color:#7a4f12;border-radius:8px;padding:5px 13px;margin:7px 0 10px}}.new span{{font-size:14px}}.new u,.hint u{{color:#2f5d50;margin-left:8px;font-weight:600}}
.add{{display:flex;gap:10px;align-items:center}}.i{{border:1px solid #cfcac4;border-radius:8px;background:#fff;padding:8px 13px;width:270px}}.ph{{color:#a8a29e}}.o{{border:1px solid #2f5d50;color:#2f5d50;border-radius:8px;padding:8px 18px;font-weight:600}}.hint{{margin-top:8px;font-size:15px}}
h3{{font-size:18px;margin:24px 0 3px}}.n{{display:flex;justify-content:space-between;align-items:center;margin-top:26px}}.b{{background:#2f5d50;color:#fff;border-radius:8px;padding:10px 26px;font-weight:600}}</style>
<div class=top><b>Picture 121</b>The store's screen: the application, step 4, Categories</div><div class=w><div class=h1>CUSTOMER APPLICATION</div><div class=h2>Main Street Wines</div><div style="color:#57534e">Please answer every question as fully as you can. The more you tell us, the better we can set up your store.</div>
<div class=c><div class=bar>{bar}</div><h1>Your categories</h1><div class=m>These are the VSS categories. Uncheck any you don't sell, and choose who manages each one.</div>
<div class=box>{''.join(row(*x) for x in C)}</div>
<h3>Is a category missing?</h3><div class=m style="margin-bottom:9px">Add it here. VSS reviews it before it's used, so every store has the same names.</div><div class=add><div class="i ph">Category name</div><span class=o>Add</span><label style="margin-left:12px"><input type=checkbox> N/A, nothing is missing</label></div>
<div class=n><span style="color:#57534e">Back</span><span class=b>Next</span></div></div></div>''')
