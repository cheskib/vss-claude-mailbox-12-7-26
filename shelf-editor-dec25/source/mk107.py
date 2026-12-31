D='<span class=d>From the demo form</span>'
def b(l,v='',w='',t=''): return f'<div class=b style="{w}"><div class=l>{(l+" "+t).strip()}</div><div class=i>{v or "&nbsp;"}</div></div>'
def yn(l,v): return f'<div class=b style="flex:none"><div class=l>{l}</div><div class=yn><label><input type=radio {"checked" if v=="Yes" else ""}> Yes</label><label><input type=radio {"checked" if v=="No" else ""}> No</label></div></div>'
n=0
def q(l,why,*bs):
    global n;n+=1
    return f'<div class=q><div><b>{n}. {l}</b> <span class=y>Why: {why}</span></div><div class=row>{"".join(bs)}</div></div>'
def one(v=''): return f'<div class=b><div class=i>{v or "&nbsp;"}</div></div>'
def ch(L,on): return ''.join(f'<label class=ck><input type=checkbox {"checked" if x in on else ""}> {x}</label>' for x in L)
def pick(L,v): return '<div class=yn>'+''.join(f'<label><input type=radio {"checked" if x==v else ""}> {x}</label>' for x in L)+'</div>'
P='font-size:13px;color:#64748b;margin:8px 0 2px'
flds=f'<div style="width:100%"><div style="{P}">Required data</div><div class=cks>{ch(["Item number","UPC","Name","Price"],["Item number","UPC","Name","Price"])}</div><div style="{P}">The rest</div><div class=cks>{ch(["Size","Department or category","Brand","Long name","Active or not","Taxable","Tax rate","Quantity on hand","Units per case","Cost","Shipping weight"],["Size","Department or category","Active or not","Taxable","Quantity on hand"])}</div></div>'
H='<div class=g>About the store</div>'
H+=q('Owner, and who we deal with day to day','we know who to call and who signs off.',b('Owner','David Klein','flex:none;width:300px'),b('Day to day','Sarah Klein','flex:none;width:300px'))
H+=q('Their stores','each store gets its own setup, hours and shelf.',b('Number of stores','2','flex:none;width:130px'),b('Address of store 1','212 Main Street, Monsey, NY 10952','flex:none;width:300px'),b('Address of store 2','40 Route 59, Nyack, NY 10960','flex:none;width:300px'))
H+=q('What it sells','we know how big the first read is.',b('Type of store','Liquor store ▾','flex:none;width:300px',D),b('How many items','3,200','flex:none;width:230px',D))
H+='<div class=g>About the POS</div>'
H+=q('Their POS','it decides how we connect and read it.',b('POS name','Sample POS','flex:none;width:300px',D),b('Version','4.2','flex:none;width:130px'))
H+=q('Their POS person','they give us the connection and answer questions about the data.',b('Name','Joe Smith','flex:none;width:165px'),b('Company','Sample POS Inc.','flex:none;width:175px'),b('Phone','845-555-0170','flex:none;width:145px'),b('Email','joe@samplepos.example','flex:none;width:220px'))
H+=q('One POS for all their stores, or one each?','one connection or several.',pick(['One for all','One each'],'One for all'),'<div class=nt>Shows only when there is more than 1 store</div>')
H+=q('Who will do the work in the POS?','the person who fixes the item lists.',b('','Sarah Klein','flex:none;width:300px'))
H+=q('The connection','no connection, no reads; a charge should be known up front.',yn('Can we connect?','Yes'),b('Who gives permission?','David Klein','flex:none;width:280px'),yn('Is there a charge?','No'))
H+=q('Which fields does it have? Check all that apply.','we need the first 4; the rest helps.',flds)
H+=q('Is the stock count accurate?','it decides whether the store sells by stock or shows every active item.',pick(['Yes','No'],'No'))
H+=q('Their own codes','store-only codes are kept apart from real barcodes.',yn('Do they make their own codes?','Yes'),b('What do they start with?','2','flex:none;width:200px'))
H+=q('How often do prices change?','tells us how often reads matter.',b('','About once a week','flex:none;width:300px'))
H+=q('Does the POS add anything in front of the UPC, like a year code?','only if yes do we cut it off.',pick(['Yes','No','Not sure'],'No'))
H+=q('Are item names shorthand or full words?','the name check knows what to expect.',pick(['Shorthand','Full words','Some of each'],'Shorthand'))
H+='<div class=g>What to expect</div>'
H+=q('What do they want from us?','so we set it up for what they need.',one('A website that shows their real shelves.'))
H+=q('When do they want to go live?','we plan the reads and research.',b('','March 1 ▾','flex:none;width:200px'))
H+=q('Challenges and worries','we deal with them before they become problems.',one('Worried about keeping prices up to date.'))
open('p107.html','w').write(f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;background:#f8fafc;color:#0f172a;font:15px Inter,Arial;width:900px}}
.top{{background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px}}.top b{{background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px}}
.w{{padding:18px 24px 30px}}.back{{color:#1d4ed8;font-size:14px;font-weight:600}}.c{{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:22px 24px;margin-top:10px}}
h1{{font-size:24px;margin:0}}h1 span{{font-size:13px;background:#d1fae5;color:#065f46;border-radius:5px;padding:3px 9px;vertical-align:4px;margin-left:8px}}
.sub{{color:#475569;margin-top:5px}}h2{{font-size:19px;margin:20px 0 0}}.g{{font-weight:800;font-size:16px;margin-top:22px;border-top:1px solid #e2e8f0;padding-top:14px;color:#213c35}}
.q{{margin-top:15px}}.y{{color:#64748b;font-size:14px}}.row{{display:flex;gap:14px;margin-top:6px;flex-wrap:wrap}}.b{{flex:1}}.cks{{display:grid;grid-template-columns:190px 225px 175px 190px;gap:8px 6px}}.ck{{white-space:nowrap}}.nt{{background:#fff8e6;color:#92400e;font-size:13px;border-radius:6px;padding:5px 10px;align-self:center}}.l:empty{{display:none}}.l{{color:#475569;font-size:14px;margin-bottom:4px;white-space:nowrap}}.i{{border:1px solid #cbd5e1;border-radius:8px;padding:9px 11px}}
.d{{background:#e0f2fe;color:#075985;font-size:12px;border-radius:4px;padding:1px 6px;margin-left:4px}}.yn{{display:flex;gap:16px;padding:9px 14px 9px 0}}input{{accent-color:#2f5d50;width:16px;height:16px;vertical-align:-3px}}
.f{{display:flex;align-items:center;gap:14px;margin-top:26px;border-top:1px solid #e2e8f0;padding-top:18px}}.s{{border:2px solid #2f5d50;color:#2f5d50;border-radius:8px;padding:10px 26px;font-weight:700}}.a{{background:#2f5d50;color:#fff;border-radius:8px;padding:12px 20px;font-weight:700;margin-left:auto}}.ok{{color:#166534;font-weight:600}}
</style><div class=top><b>Picture 107</b>Super admin's screen: the intake questions for one new store</div><div class=w><div class=back>← All leads</div><div class=c>
<h1>Main Street Wines<span>Talked</span></h1><div class=sub>David Klein, david@example.com, (845) 555-0142</div>
<h2>Intake questions</h2><div class=sub>The store sees all of these answers on its application, and can correct any of them.</div>{H}
<div class=f><span class=s>Save</span><span class=ok>✓ Saved, 3:41 PM</span><span class=a>Send the full application</span></div></div></div>''')
