def f(l,v='',na=None,hint='',bad=False,note=''):
    n=''
    if na is not None: n=f'<label class=na><input type=checkbox {"checked" if na else ""}> N/A</label>'
    val='N/A' if na else v
    c=' bad' if bad else (' off' if na else '')
    return f'<div class=f><div class=l>{l}</div><div class=r><div class="i{c}">{val or "&nbsp;"}</div>{n}</div>{f"<div class=h>{hint}</div>" if hint else ""}{"<div class=e>Still needs an answer."+note+"</div>" if bad else ""}</div>'
steps=[('1. Login','d'),('2. Store','c'),('3. Your team',''),('4. Categories',''),('5. POS',''),('6. Getting ready',''),('7. Terms','')]
bar=''.join(f'<span class="s {k}">{t}</span>' for t,k in steps)
D=[('Sunday','10:00 AM','6:00 PM'),('Monday','9:00 AM','9:00 PM'),('Tuesday','9:00 AM','9:00 PM'),('Wednesday','9:00 AM','9:00 PM'),('Thursday','9:00 AM','9:00 PM'),('Friday','9:00 AM','3:00 PM'),('Saturday',None,None)]
def row(d,o,c):
    box=lambda v:f'<span class="tm{"" if v else " off"}">{v+" ▾" if v else "&nbsp;"}</span>'
    x='<span class=cp>Copy to Tuesday through Friday</span>' if d=='Monday' else ''
    return f'<div class=dr><b>{d}</b>{box(o)}<span>to</span>{box(c)}<label class=na><input type=checkbox {"" if o else "checked"}> Closed</label>{x}</div>'
hrs=''.join(row(*r) for r in D)
open('p101.html','w').write(f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;background:#f8f6f2;color:#2c2c2a;font:15px Inter,Arial;width:1000px}}
.top{{background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px}}.top b{{background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px}}
.w{{padding:26px 50px 40px}}.k{{color:#7a5a3a;font-weight:600;font-size:14px;margin-bottom:12px}}
.c{{background:#fff;border:1px solid #e7e5e4;border-radius:16px;padding:28px 32px}}
.bar{{display:flex;gap:8px;margin-bottom:22px}}.s{{flex:1;text-align:center;border-radius:6px;padding:7px 2px;font-size:13px;background:#efe7df;color:#78716c;white-space:nowrap}}.s.d{{background:#d3e4dc;color:#2f5d50}}.s.c{{background:#2f5d50;color:#fff;padding:7px 2px;border:0;border-radius:6px}}
h1{{font:600 30px Georgia,serif;margin:0 0 6px}}.sub{{color:#57534e;margin-bottom:18px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:16px 22px}}.full{{grid-column:1/3}}
.l{{color:#57534e;margin-bottom:5px}}.r{{display:flex;align-items:center;gap:12px}}.i{{flex:1;border:1px solid #d6d3d1;border-radius:8px;padding:10px 12px}}.i.off{{background:#f5f5f4;color:#78716c}}.i.bad{{border:2px solid #b91c1c}}
.na{{white-space:nowrap}}.h{{color:#78716c;font-size:13px;margin-top:4px}}.e{{color:#b91c1c;font-size:14px;margin-top:4px;font-weight:600}}
.dr{{display:flex;align-items:center;gap:12px;margin-bottom:7px}}.dr b{{width:95px;font-weight:600}}.tm{{border:1px solid #d6d3d1;border-radius:8px;padding:8px 11px;width:104px}}.tm.off{{background:#f5f5f4}}.cp{{color:#2f5d50;text-decoration:underline;font-size:14px;margin-left:6px}}table{{border-collapse:collapse;border:1px solid #e7e5e4}}td{{border-top:1px solid #e7e5e4;padding:7px 14px}}td:first-child{{color:#57534e}}input{{accent-color:#2f5d50;width:16px;height:16px;vertical-align:-3px}}
.p{{background:#fef2f2;color:#991b1b;border-radius:8px;padding:12px 16px;margin-top:20px}}.p u{{font-weight:600}}
.n{{display:flex;justify-content:space-between;align-items:center;margin-top:18px}}.b{{background:#2f5d50;color:#fff;border-radius:8px;padding:11px 26px;font-weight:600}}
</style><div class=top><b>Picture 101</b>The store's screen: NEW STORE APPLICATION, step 2</div><div class=w><div class=k>VSS · Store sign-up</div><div class=c><div class=bar>{bar}</div>
<h1>Your store</h1><div class=sub>Please answer every question. If one doesn't apply to you, check N/A.</div>
<div class=g>{f("Business legal name","Main Street Wines Inc.")}{f("Store name shoppers see","Main Street Wines")}
<div class=full>{f("Address","212 Main Street, Monsey, NY 10952")}</div>
{f("Store phone","(845) 555-0142")}{f("Mobile phone","",False,"For texts and WhatsApp.",True," Type it, or check N/A.")}
<div class=full><div class=l>Store hours</div>{hrs}</div>
{f("Your website today","",True)}</div>
<div class=p>1 question on this page still needs an answer: <u>Mobile phone</u></div>
<div class=n><span style="color:#57534e">Back</span><span><span class=b>Next</span></span></div><div style="text-align:right;color:#78716c;font-size:13px;margin-top:10px">Your answers are saved as you go.</div></div></div>''')
