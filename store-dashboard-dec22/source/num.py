# usage: num.py N src.html -> adds "Picture N" to the dark top bar
import sys,re
n,f=sys.argv[1:]; h=open(f).read()
h=re.sub(r'<span class=pn.*?</span>','',h)
h,k=re.subn(r'(padding:15px 28px">)',rf'\1<span class=pn style="background:#ffd45e;color:#1c1917;border-radius:8px;padding:4px 14px;margin-right:16px">Picture {n}</span>',h,count=1); assert k==1
open(f,'w').write(h)
