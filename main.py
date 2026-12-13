import os
i,o=[os.getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())for x in('INPUT','OUTPUT')];n,=os.listdir(i)
L=open(i+'/'+n).read().split();N=lambda:int(L.pop(0));A=''
for _ in[0]*N():
 r=N();w=N()+1;h='#'*w;g=h+'#'.join(map(L.pop,[0]*r))+h;F=g.find;f={F('S')};v={*f};e=F('E');d=0
 while f and e not in f:f={q for p in f for q in(p+1,p-1,p+w,p-w)if g[q]>'#'}-v;v|=f;d+=1
 A+=f'{d*(e in f)or-1}\n'
open(o+'/'+n[:-2]+'out','w').write(A)
