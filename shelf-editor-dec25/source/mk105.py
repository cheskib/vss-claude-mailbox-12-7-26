import re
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
H=[('Purim','Tue, Mar 23',0),('Pesach, first days','Thu, Apr 22 and Fri, Apr 23',1),('Chol Hamoed Pesach','Sat, Apr 24 to Tue, Apr 27',0),('Pesach, last days','Wed, Apr 28 and Thu, Apr 29',1),('Shavuos','Fri, Jun 11 and Sat, Jun 12',1),("Tisha B'Av",'Thu, Aug 12',0),('Rosh Hashanah','Sat, Oct 2 and Sun, Oct 3',1),('Yom Kippur','Mon, Oct 11',1),('Sukkos, first days','Sat, Oct 16 and Sun, Oct 17',1),('Chol Hamoed Sukkos','Mon, Oct 18 to Fri, Oct 22',0),('Shemini Atzeres and Simchas Torah','Sat, Oct 23 and Sun, Oct 24',1)]
def ft(d):
    p=re.split(' and | to ',d);b=lambda v:f'<span class=db>{v} ▾</span>'
    return b(p[0])+'<span class=tt>to</span>'+b(p[-1])
hol=''.join(f'<div class=hr><b>{n}</b>{ft(d)}<span class=tg><i class="{"on" if c else ""}">Closed</i><i class="{"" if c else "gn"}">Open</i></span></div>' for n,d,c in H)

NT={'Columbus Day':'Same day as Yom Kippur. You close for Yom Kippur, so you are closed that day.','Christmas Day':'On both lists. One answer counts for both.'}
def rows(L):return ''.join(f'<div class=hr><b>{n}</b>{ft(d)}<span class=tg><i class="{"on" if c else ""}">Closed</i><i class="{"" if c else "gn"}">Open</i></span></div>'+(f'<div style="color:#92400e;background:#fff8e6;border-radius:6px;font-size:13px;padding:4px 10px;margin:0 0 7px;display:inline-block">{NT[n]}</div>' if n in NT else '') for n,d,c in L)
C=[('Good Friday','Fri, Mar 26',1),('Easter Sunday','Sun, Mar 28',1),('Christmas Day','Sat, Dec 25',1)]
F=[("New Year's Day",'Fri, Jan 1',1),('Martin Luther King Jr. Day','Mon, Jan 18',1),("Presidents' Day",'Mon, Feb 15',1),('Memorial Day','Mon, May 31',1),('Juneteenth','Sat, Jun 19',1),('Independence Day','Sun, Jul 4',1),('Labor Day','Mon, Sep 6',1),('Columbus Day','Mon, Oct 11',0),('Veterans Day','Thu, Nov 11',0),('Thanksgiving','Thu, Nov 25',1),('Christmas Day','Sat, Dec 25',1)]
def sec(t,n,body,on=True):
    k='Hide ▴' if body else 'Show ▾'
    return f'<div class=hb style="margin-bottom:10px"><div class=sh><label><input type=checkbox {"checked" if on else ""}> <b>{t}</b></label><span class=mu>{n}</span><span class=op>{k}</span></div>{body}</div>'
own='<div class=hr><span class="db" style="width:240px;margin-right:7px">Family wedding</span>'+ft('Mon, Aug 2 to Tue, Aug 3')+'<span class=tg><i class=on>Closed</i><i>Open</i></span></div><div class=hr><label><input type=checkbox> Same dates every year</label></div><div class=hr style="color:#2f5d50;font-weight:600">+ Add another</div>'
blk='<div class=h style="margin:-2px 0 10px">We filled in the dates for the next 12 months. Change any that are different for you. We\'ll do the same every year.<br>If two holidays fall on the same day and one says Closed, you\'re closed.</div>'+sec('Jewish holidays','7 closed, 4 open','')+sec('Christian holidays','3 closed',rows(C))+sec('Federal holidays','9 closed, 2 open',rows(F))+sec('My own dates','1 closed',own)
open('p105.html','w').write(f'''<!doctype html><meta charset=utf8><style>
body{{margin:0;background:#f8f6f2;color:#2c2c2a;font:15px Inter,Arial;width:1000px}}
.top{{background:#213c35;color:#fff;font-weight:700;font-size:18px;padding:14px 22px}}.top b{{background:#ffd45e;color:#1c1917;border-radius:7px;padding:4px 13px;margin-right:18px}}
.w{{padding:26px 50px 40px}}.k{{color:#7a5a3a;font-weight:600;font-size:14px;margin-bottom:12px}}
.c{{background:#fff;border:1px solid #e7e5e4;border-radius:16px;padding:28px 32px}}
.bar{{display:flex;gap:8px;margin-bottom:22px}}.s{{flex:1;text-align:center;border-radius:6px;padding:7px 2px;font-size:13px;background:#efe7df;color:#78716c;white-space:nowrap}}.s.d{{background:#d3e4dc;color:#2f5d50}}.s.c{{background:#2f5d50;color:#fff;padding:7px 2px;border:0;border-radius:6px}}
h1{{font:600 30px Georgia,serif;margin:0 0 6px}}.sub{{color:#57534e;margin-bottom:18px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:16px 22px}}.full{{grid-column:1/3}}
.l{{color:#57534e;margin-bottom:5px}}.r{{display:flex;align-items:center;gap:12px}}.i{{flex:1;border:1px solid #d6d3d1;border-radius:8px;padding:10px 12px}}.i.off{{background:#f5f5f4;color:#78716c}}.i.bad{{border:2px solid #b91c1c}}
.na{{white-space:nowrap}}.h{{color:#78716c;font-size:13px;margin-top:4px}}.e{{color:#b91c1c;font-size:14px;margin-top:4px;font-weight:600}}
.dr{{display:flex;align-items:center;gap:12px;margin-bottom:7px}}.dr b{{width:95px;font-weight:600}}.tm{{border:1px solid #d6d3d1;border-radius:8px;padding:8px 11px;width:104px}}.tm.off{{background:#f5f5f4}}.cp{{color:#2f5d50;text-decoration:underline;font-size:14px;margin-left:6px}}.hb{{border:1px solid #e7e5e4;border-radius:10px;padding:14px 16px;width:740px}}.hr{{display:flex;align-items:center;border-top:1px solid #eee9e4;padding:6px 0}}.hr b{{width:265px;font-weight:600}}.db{{border:1px solid #d6d3d1;border-radius:7px;padding:5px 9px;width:96px;font-size:14px;white-space:nowrap}}.tt{{margin:0 9px}}.tg{{margin-left:18px}}.tg i{{font-style:normal;display:inline-block;border:1px solid #d6d3d1;padding:4px 13px;font-size:14px;color:#78716c}}.tg i:first-child{{border-radius:7px 0 0 7px}}.tg i:last-child{{border-radius:0 7px 7px 0;border-left:0}}.tg .on{{background:#fbe9e7;color:#b91c1c;font-weight:600}}.tg .gn{{background:#d3e4dc;color:#2f5d50;font-weight:600}}.sh{{display:flex;align-items:center;gap:14px;padding:3px 0 8px}}.mu{{color:#78716c;font-size:14px}}.op{{color:#2f5d50;font-weight:600;margin-left:6px}}table{{border-collapse:collapse;border:1px solid #e7e5e4}}td{{border-top:1px solid #e7e5e4;padding:7px 14px}}td:first-child{{color:#57534e}}input{{accent-color:#2f5d50;width:16px;height:16px;vertical-align:-3px}}
.p{{background:#fef2f2;color:#991b1b;border-radius:8px;padding:12px 16px;margin-top:20px}}.p u{{font-weight:600}}
.n{{display:flex;justify-content:space-between;align-items:center;margin-top:18px}}.b{{background:#2f5d50;color:#fff;border-radius:8px;padding:11px 26px;font-weight:600}}
</style><div class=top><b>Picture 105</b>The store's screen: NEW STORE APPLICATION, step 2, the holidays part</div><div class=w><div class=k>VSS · Store sign-up</div><div class=c><div class=bar>{bar}</div>
<h1>Your store</h1>
<div class=g><div class=full><div class=l>Which holidays do you close for? Check all that apply.</div>{blk}
<label style="display:block;margin-top:14px"><input type=checkbox> None. We're open on every holiday.</label></div>
</div></div></div>''')
