s=open('mk73.py').read()
s=s.replace("Picture 73","Picture 74").replace("organized by version</div>","bottles that need to come off</div>").replace("p73.html","p74.html")
s=s.replace("<img src=w{n}.webp>","<div style=\"position:relative\"><img src=w{n}.webp>{ring if n==3 else ''}</div>")
s=s.replace("Download</div></div></div>'''","Download</div></div>{note if n==3 else ''}</div>'''")
s=s.replace("def bay(n):","""R=lambda x:f'<i style="position:absolute;left:{x/11.61-.7:.2f}%;top:61%;width:6.6%;height:25.8%;border:2.5px solid #ff7a00;border-radius:8px;box-shadow:0 0 0 1px #fff"></i>'
ring=R(512)+R(769)
note='<div style="background:#fff4e5;border-top:1px solid #fcd9a8;padding:10px 14px"><b style="color:#b45309">2 bottles need to come off</b><div style="margin:6px 0 10px;line-height:1.55">1. Jeunesse Rosé: no longer sold<br>2. Jezreel Alfa: turned off by the store</div><span class="b" style="background:#b45309;border-color:#b45309;color:#fff;display:inline-block">Refresh this bay</span></div>'
def bay(n):""",1)
s=s.replace("3 on the site</b>","3 on the site</b><b style=\"color:#b45309\">1 bay needs a refresh</b>")
s=s.replace('gap:14px">{bay(1)}','gap:14px;align-items:flex-start">{bay(1)}').replace("line-height:1.55","font-size:14.5px;line-height:1.55")
open('mk74b.py','w').write(s); exec(s)
