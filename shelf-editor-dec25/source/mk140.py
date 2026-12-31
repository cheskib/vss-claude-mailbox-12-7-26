on=[("Dana Miller","dana@example.com","Harbor Wine & Spirits","Owner","Today, 9:12 AM"),
("Sam Ortiz","sam@example.com","Harbor Wine & Spirits","Manager","Yesterday, 6:40 PM"),
("Riley Chen","riley@example.com","Harbor Wine & Spirits","Category manager<i>Wine, Vodka</i>","Dec 28, 2:15 PM"),
("Jordan Blake","jordan@example.com","Hilltop Liquors","Owner","Dec 30, 11:05 AM"),
("Casey Brooks","casey@example.com","Hilltop Liquors","Orders only","Never"),
("Jordan Blake","jordan@example.com","Main Street Wines","Owner","Dec 30, 11:05 AM")]
sw='<span class="sw"><u></u></span><b class="g">On</b>'
rows=''.join(f'<tr><td><b>{n}</b><i>{e}</i></td><td>{s}</td><td>{r}</td><td>{l}</td><td class="nw">{sw}</td><td><span class="btn">Change</span></td></tr>' for n,e,s,r,l in on)
q='<span class="q">?</span>'
html=f'''<!doctype html><meta charset=utf-8><style>
*{{box-sizing:border-box}}body{{margin:0;background:#f4f1ea;font:16px Inter,Arial;color:#1f1d1a;padding:0 0 40px}}
.top{{background:#fbf9f5;border-bottom:1px solid #e0ddd3;padding:13px 30px;color:#6f6a63}}.top a{{color:#2f5d50}}.w{{padding:22px 30px}}
h1{{font-size:27px;margin:0 0 14px}}.bar{{display:flex;gap:12px;margin-bottom:16px}}.in{{background:#fff;border:1px solid #cfc8bb;border-radius:9px;padding:10px 14px;color:#6f6a63;width:270px}}.sel{{color:#1f1d1a;width:190px;display:flex;justify-content:space-between}}
.card{{background:#fff;border:1px solid #e0ddd3;border-radius:14px;padding:4px 22px;width:max-content}}.f{{display:flex;align-items:center;gap:12px;padding:15px 0;border-top:1px solid #e8e4da;font-size:17px;font-weight:600}}.f:first-child{{border:0}}
.n{{min-width:26px;color:#6f6a63}}.red{{color:#b3402a}}.o{{margin-left:auto;color:#2f5d50;font-size:15px}}.q{{display:inline-block;width:19px;height:19px;border:1px solid #c99a3b;border-radius:50%;color:#a8751a;font-size:12px;text-align:center;line-height:17px;font-weight:700}}
table{{border-collapse:collapse;margin:0 0 14px 38px}}th{{text-align:left;font-size:14px;color:#6f6a63;font-weight:600;padding:4px 26px 7px 0}}td{{padding:10px 26px 10px 0;border-top:1px solid #eee9df;vertical-align:top}}td:last-child,th:last-child{{padding-right:0}}
i{{display:block;font-style:normal;color:#6f6a63;font-size:14px;margin-top:2px}}.btn{{border:1px solid #cfc8bb;border-radius:8px;padding:5px 13px;font-weight:600;font-size:14.5px;background:#fff;white-space:nowrap}}.gr{{background:#2f5d50;color:#fff;border-color:#2f5d50}}
.nw{{white-space:nowrap}}.sw{{display:inline-block;width:40px;height:23px;border-radius:12px;background:#2f5d50;position:relative;vertical-align:-6px;margin-right:8px}}.sw u{{position:absolute;right:3px;top:3px;width:17px;height:17px;border-radius:50%;background:#fff}}.g{{color:#2f5d50}}
</style><div class=top><a>Super admin</a> &nbsp;›&nbsp; <b style="color:#1f1d1a">People</b></div><div class=w><h1>People in every store</h1>
<div class=bar><div class=in>Search a name or email</div><div class="in sel"><span>All stores</span><span>▾</span></div></div>
<div class=card>
<div class=f><span class="n red">1</span>Waiting for your OK {q}<span class=o>Close ▲</span></div>
<table><tr><td><b>Taylor Reed</b><i>taylor@example.com</i></td><td>Hilltop Liquors</td><td>Manager</td><td>Joined today, 8:30 AM</td><td><span class="btn gr">Approve</span></td><td><span class=btn>Turn down</span></td></tr></table>
<div class=f><span class=n>6</span>Can sign in {q}<span class=o>Close ▲</span></div>
<table><tr><th>Person<th>Store<th>Role<th>Last signed in<th>Access<th></tr>{rows}</table>
<div class=f><span class=n>2</span>Invited, not joined yet {q}<span class=o>Open ▼</span></div>
<div class=f><span class=n>1</span>Turned off {q}<span class=o>Open ▼</span></div>
</div></div>'''
open('mk140.html','w').write(html)
