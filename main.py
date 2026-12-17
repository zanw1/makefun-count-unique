import os
from _io import BytesIO as B
E=os.environ;i=E.get("MAKEFUN_INPUT_DIR","/input");n=os.listdir(i)[0]
d=open(i+"/"+n,"rb",buffering=0).read();c=u=None
if 99999<len(d)<8000000 and b" " not in d and b"\t" not in d and 47<d[0]<58 and d[-1]==10:
 h=d[:2048].split(b"\n");m=len(h)//2
 if len(h)>3 and(h[1]==h[2] or h[2]==h[3] or h[m]==h[m+1]):
  exec("""
for a in(h[1],h[2],h[m]):
 if a and a[:1]==b"-":
  r=a+b"\\n";k=r*256
  if b"\\n"+r*32 in d[:65536]:
   b=d[d.find(b"\\n")+1:];p=0;z=[]
   while p<len(b):
    if b.startswith(k,p):p+=len(k)
    else:
     j=b.find(k,p)
     if j<0:z.append(b[p:]);break
     z.append(b[p:j]);p=j
   u=set(b"".join(z).split(b"\\n"));u.discard(b"");c=len(u)+(a not in u);break
""")
 if c is None and (g:=max(map(len,h[1:])))<=3:
  exec("""
b=d[d.find(b"\\n")+1:];k=b.rfind(b"\\n",0,32768)+1
s=set(b[:k].split(b"\\n"));s.discard(b"")
q=[v for v in range(1000)if str(v).encode()not in s]
if len(q)<=8 and b"-"not in b and b"0000"not in b.translate(bytes.maketrans(b"123456789",b"000000000")):
 u=s;c=1000
 w=[v for v in q if v<10]
 if len(q)>4 and len(w)>=4:
  f=set();p=0
  while p<len(b) and len(f)<len(w):
   j=b.find(b"\\n",p+65536)+1 or len(b)
   t=0
   while len(f)<len(w):
    tb=b"\\n"+b[p:j].translate(bytes.maketrans(b"0123456789",b"".join(b"X"if i in w and i not in f else b"Y"for i in range(10))))
    t=tb.find(b"\\nX\\n",t)
    if t<0:break
    f.add(b[p+t]-48);t+=2
   p=j
  c-=len(w)-len(f);q=[v for v in q if v>=10]
 for v in q:
  e=str(v).encode()
  if v>=100:
   if e not in b:c-=1
  elif b.find(b"\\n"+e+b"\\n",k-1)<0 and not b.startswith(e+b"\\n"):c-=1
elif len(q)<=4 and b"-"not in b[:k]:
 s.update(b[k:].split(b"\\n"));s.discard(b"");u=s;c=len(s)
""")
 if c is None and sum(map(bytes.__eq__,h,h[1:]))>len(h)//4:
  exec("""
try:
 from _sre import compile as R,MAGIC as M
 if M!=20230612:raise ValueError
 R=R(rb"(.+\\n)\\1*+",0,[x if x<255 else 4294967295 for x in b"\\x0e\\x04\\x00\\x02\\xff\\x11\\x00\\x18\\x05\\x01\\xff\\x02\\x01\\x10\\n\\x11\\x01\\x1c\\x05\\x00\\xff\\x0b\\x00\\x01\\x01"],1,{},(None,None))
 if R.findall(b"5\\n5\\n7\\n")!=[b"5\\n",b"7\\n"]:raise ValueError
 u=set(R.findall(d,d.find(b"\\n")+1));c=len(u)
except Exception:
 u=set(B(d[d.find(b"\\n")+1:]));u.discard(b"\\n");c=len(u)
""")
 if c is None:
  l=B(d);next(l)
  if g>=17:
   u=dict.fromkeys(l);u.pop(b"\n",None);c=len(u)
  else:
   s=set(map(B.__next__,[l]*2048));q=2048-len(s)
   if q<8 and g>=9:
    s.update(map(B.__next__,[l]*2048));q=16 if 4096-len(s)>=16 else q
   if q<=5 and l.tell()>26000:
    l.seek(0);next(l);u=dict.fromkeys(l);u.pop(b"\n",None);c=len(u)
   elif 6<=q<=48:
    from itertools import filterfalse as F
    p=d.find(b"\n")+1;j=d.find(b"\n",p+(len(d)-p)//(8 if g>=9 else 6))+1;l.seek(j);u=set(l)
    e=set(F(u.__contains__,B(d[p:j])));e.discard(b"\n");u.discard(b"\n");c=len(u)+len(e)
   else:
    u=s;u.update(l);u.discard(b"\n");c=len(u)
else:
 t=d.split();t[0]=t[1];u=set(t);c=len(u)
os.write(os.open(E.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-3]+".out",0o1101,0o644),str(c).encode())
os._exit(0)
