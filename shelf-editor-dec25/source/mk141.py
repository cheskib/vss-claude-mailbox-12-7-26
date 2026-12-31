def q(l,h,req=False,new=False): return f'<div class="q{" new" if new else ""}"><div class=l>{l}{"<em> *</em>" if req else ""}{"<s>New</s>" if new else ""}</div>{h}</div>'
b=lambda v='',c='':f'<div class="b {c}">{v}</div>'
r=lambda *o:'<div class=r>'+''.join(f'<span><u></u>{x}</span>' for x in o)+'</div>'
sel='<div class="b sl"><span>Choose one</span><span>▾</span></div>'
form=(q('Store name',b(),1)+q('How many stores do you have?',b('1','n'),1,1)
+q('Store address',b('<i>Street address</i>')+'<div class=row>'+b('<i>City</i>','c')+b('<i>State</i>','s')+b('<i>Zip</i>','z')+'</div>',1,1)
+q('Your name',b(),1)+q('Email',b(),1)+q('Phone',b())+q('Type of store',sel,1)+q('How many SKUs do you sell?',b())+q('Which POS system do you use?',b())
+q('Do you sell online today?',r('Yes','No'))+q('Your website',b('<i>Leave blank if none</i>'))+q('How do you prefer we reach out to you?',r('Call','Text','WhatsApp','Email'))+q("Anything else you'd like to share?",b('','t')))
open('mk141.html','w').write(f'''<!doctype html><meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;background:#f5f8f8;font:15px Inter,Arial;color:#0f172a;padding:0 0 30px}}
.h{{display:flex;justify-content:space-between;padding:16px 34px;color:#6b7280}}.h b{{color:#4f46e5;font-size:22px;margin-right:8px}}.card{{width:576px;margin:6px auto 0;background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:24px}}
h1{{font-size:24px;margin:0;font-weight:800}}.sv{{color:#047857;font-weight:700;font-size:13px;margin-top:5px}}.q{{margin-top:15px}}.l{{font-weight:700;font-size:14px;margin-bottom:5px}}em{{color:#e11d48;font-style:normal}}
.b{{border:1px solid #cbd5e1;border-radius:8px;height:40px;padding:9px 12px;background:#fff}}.n{{width:80px}}.t{{height:78px}}.sl{{display:flex;justify-content:space-between}}i{{font-style:normal;color:#94a3b8}}.row{{display:flex;gap:8px;margin-top:8px}}.c{{flex:1}}.s{{width:90px}}.z{{width:110px}}
.r{{display:flex;gap:20px;padding:3px 0}}.r u{{display:inline-block;width:15px;height:15px;border:1.5px solid #64748b;border-radius:50%;vertical-align:-2px;margin-right:7px}}
.new{{background:#fffbe6;margin-left:-12px;margin-right:-12px;padding:10px 12px 12px;border-radius:10px}}s{{text-decoration:none;background:#ffd25a;border-radius:5px;padding:1px 7px;font-size:12px;margin-left:8px}}.go{{background:#047857;color:#fff;text-align:center;font-weight:700;border-radius:8px;padding:12px;margin-top:20px}}</style>
<div class=h><span><b>VSS</b>Virtual Store Systems</span><span>← Home</span></div><div class=card><h1>Request a demo</h1><div class=sv>Your answers are saved as you go.</div>{form}<div class=go>Send</div></div>''')
