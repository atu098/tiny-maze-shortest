import os
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(i)[0]
t=iter(open(i+'/'+n).read().split());a=''
for _ in' '*int(next(t)):
 R=int(next(t));W=int(next(t))+1
 g='#'*W+'#'.join(next(t)for _ in' '*R)+'#'*W
 e=g.find('E');f=v={g.find('S')};d=0
 while f and e not in f:
  f={w for q in f for u in(1,-1,W,-W)if g[w:=q+u]!='#'}-v;v|=f;d+=1
 a+=f'{d*(e in f)or-1}\n'
open(o+'/'+n[:-2]+'out','w').write(a)
