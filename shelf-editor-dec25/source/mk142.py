R=lambda l,v:f'<div class=k><b>{l}</b><span>{v}</span></div>'
M=lambda l,h:f'<div class="k m"><b>{l}</b><span>{h}</span></div>'
b=lambda w,v='':f'<span class=b style="width:{w}px">{v}</span>'
tag='<i>From the demo form</i>'
radio='<span class=r><u></u>Yes</span><span class=r><u></u>No</span>'
F=lambda l,w,v='',t='':f'<div><small>{l}{t}</small>{b(w,v)}</div>'
open('mk142.html','w').write(f'''<!doctype html><meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;background:#f8fafc;font:15px Inter,Arial;color:#0f172a;padding:22px 34px}}
.top{{font-size:14px;color:#64748b;margin-bottom:12px}}.top a{{color:#4338ca;font-weight:700}}.card{{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:22px 24px;width:790px}}h1{{font-size:25px;margin:0;font-weight:800}}h1 span{{font-size:14px;background:#dbeafe;color:#1e40af;border-radius:5px;padding:3px 9px;vertical-align:4px;margin-left:8px}}
h2{{font-size:16px;color:#334155;margin:20px 0 6px}}.k{{display:flex;align-items:center;padding:4px 0}}.k b{{width:235px;color:#475569}}.am{{background:#fff8e6;border:1px solid #f0d9a0;border-radius:11px;padding:12px 16px;margin-top:14px}}.am .t{{font-weight:800;color:#8a4b08;margin-bottom:5px}}.am small{{color:#7a6a4d;font-size:14px;font-weight:400;margin-left:6px}}
.b{{display:inline-block;height:38px;border:1px solid #cbd5e1;border-radius:8px;background:#fff;padding:9px 11px;vertical-align:middle;white-space:nowrap}}.r{{margin-right:18px}}.r u{{display:inline-block;width:15px;height:15px;border:1.5px solid #64748b;border-radius:50%;background:#fff;vertical-align:-2px;margin-right:6px}}
.f{{display:flex;flex-wrap:wrap;gap:10px 12px;margin-top:6px}}.f small{{display:block;font-size:14px;color:#475569;margin-bottom:4px}}i{{font-style:normal;background:#f0f9ff;color:#075985;font-size:11.5px;font-weight:600;border-radius:4px;padding:1px 6px;margin-left:6px}}.n{{margin-top:14px}}.g{{color:#64748b}}</style>
<div class=top><a>Super admin</a> &nbsp;›&nbsp; <a>All leads</a> &nbsp;›&nbsp; Hilltop Liquors</div><div class=card><h1>Hilltop Liquors<span>New</span></h1>
<h2>Demo request</h2>{R('Jordan Blake','jordan@example.com, 718-555-0142')}{R('Type of store','Liquor store')}{R('Number of stores','3')}{R('Main store','120 Main Street, Brooklyn, NY 11230')}{R('How they prefer we reach out','WhatsApp')}{R('Came in','Dec 31, 10:16 AM')}
<div class=am><div class=t>Not answered: 5 <small>Fill these in when you talk to the store.</small></div>
{M('SKUs they sell',b(150))}{M('POS system',b(300))}{M('Sells online today',radio)}{M('Website',b(300))}{M('Anything else',b(520))}</div>
<h2>Intake questions (ask on the call)</h2><b style="color:#064e3b;font-size:14px">About the store</b>
<div class=n><b>1. Owner and manager</b> <span class=g>Leave Manager blank if the owner runs the store.</span><div class=f>{F('Owner',230)}{F('Manager',230)}</div></div>
<div class=n><b>2. Their stores</b><div class=f>{F('Number of stores',120,'3',)}{F('Address of store 1 (main)',330,'120 Main Street, Brooklyn, NY 11230',tag)}</div><div class=f>{F('Address of store 2',330)}{F('Address of store 3',330)}</div></div>
</div>''')
