sw=lambda on:f'<span class=sw style="background:{"#15803d" if on else "#cbd5e1"}"><i style="{"right" if on else "left"}:3px"></i></span><b style="color:{"#15803d" if on else "#64748b"}">{"On the site" if on else "Off"}</b>'
def bay(n):
    return f'''<div class=bay><img src=w{n}.webp><div style="padding:12px 14px"><div class=r style="justify-content:space-between"><b style="font-size:18px">Bay {n}</b><span class=r style="gap:8px">{sw(1)}</span></div>
<div class=g style="margin:8px 0">Place on the site <span class=in>{n}</span></div><div class=l>Rename &nbsp; Make again &nbsp; Download</div></div></div>'''
btn=lambda t,k='':f'<span class="b {k}">{t}</span>'
h=f'''<!doctype html><meta charset=utf8><style>*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,"DejaVu Sans",sans-serif;font-size:16px;color:#111827;background:#f8fafc;width:1120px}}
.r{{display:flex;align-items:center;gap:14px}}.g{{color:#64748b}}.t span{{padding:12px 16px;color:#4b5563;font-weight:600}}.t .a{{color:#4338ca;border-bottom:3px solid #4338ca}}
.v{{background:#fff;border:1px solid #d1d5db;border-radius:12px;margin-top:16px;padding:16px 20px}}.b{{border:1.5px solid #d1d5db;border-radius:8px;padding:8px 16px;font-weight:700;background:#fff}}.on{{background:#15803d;border-color:#15803d;color:#fff}}.dis{{color:#b6bcc6;border-color:#e5e7eb}}
.sw{{display:inline-block;width:42px;height:24px;border-radius:12px;position:relative}}.sw i{{position:absolute;top:3px;width:18px;height:18px;border-radius:50%;background:#fff}}
.bay{{width:330px;border:1px solid #e5e7eb;border-radius:10px;overflow:hidden}}.bay img{{width:100%;display:block}}.in{{border:1.5px solid #d1d5db;border-radius:6px;padding:2px 12px;color:#111827;margin-left:6px}}.l{{color:#4338ca;font-weight:600;font-size:15px}}</style>
<div style="background:#213c35;color:#fff;font-weight:700;font-size:22px;padding:15px 28px"><span style="background:#ffd45e;color:#1c1917;border-radius:8px;padding:4px 14px;margin-right:16px">Picture 73</span>Mock-up: PRR Management, organized by version</div>
<div style="padding:20px 28px 30px"><div class=r style="justify-content:space-between"><span class=g>Super admin: Bay Editor, Orlander's</span><span class=l>← Back to Categories</span></div>
<div style="font-size:26px;font-weight:700;margin:4px 0 8px">Wine</div>
<div class=t style="border-bottom:1px solid #e5e7eb;display:flex"><span>Bay Editing</span><span>VSS Results</span><span>PRR Results</span><span class=a>PRR Management</span><span>Soft-Deletes</span></div>
<div class=v><div class=r><span class=g>▼</span><b style="font-size:20px">Wine, regular</b><span class=g>3 bays</span><b style="color:#15803d">3 on the site</b><span class=r style="margin-left:26px;gap:10px">{btn('Turn all on','dis')}{btn('Turn all off')}</span></div>
<div class=r style="margin-top:16px;gap:14px">{bay(1)}{bay(2)}{bay(3)}</div></div>
<div class=v><div class=r><span class=g>▶</span><b style="font-size:20px">Wine, holidays</b><span class=g>4 bays</span><b class=g>All off</b><span class=r style="margin-left:26px;gap:10px">{btn('Turn all on','on')}{btn('Turn all off','dis')}</span></div></div>
</div>'''
open('p73.html','w').write(h)
