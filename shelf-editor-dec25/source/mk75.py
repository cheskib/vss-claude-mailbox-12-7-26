s=open('mk73.py').read()
s=s.replace("Picture 73","Picture 75").replace("organized by version</div>","a bay that needs a refresh</div>").replace("p73.html","p75.html")
s=s.replace("<img src=w{n}.webp>","<div style=\"position:relative\"><img src=w{n}.webp>{ring if n==3 else ''}</div>")
s=s.replace("Download</div></div></div>'''","Download</div></div>{note if n==3 else ''}</div>'''")
s=s.replace("def bay(n):","""R=lambda x:f'<i style="position:absolute;left:{x/11.61-.7:.2f}%;top:61%;width:6.6%;height:25.8%;border:2.5px solid #ff7a00;border-radius:8px;box-shadow:0 0 0 1px #fff"></i>'
ring=''
note='<div style="background:#fff4e5;padding:11px 14px;font-weight:700"><span style="color:#b45309">2 bottles to take off</span> <span class=l style="margin-left:10px;font-size:16px">Open this bay →</span></div>'
def bay(n):""",1)
s=s.replace("3 on the site</b>","3 on the site</b><b style=\"color:#b45309\">1 bay needs a refresh</b>")
s=s.replace('gap:14px">{bay(1)}','gap:14px;align-items:flex-start">{bay(1)}').replace("line-height:1.55","font-size:14.5px;line-height:1.55")
s=s.replace("<div class=bay>","<div class=bay style=\"{'border:4px solid #f08c00' if n==3 else ''}\">")
open('mk75b.py','w').write(s); exec(s)
