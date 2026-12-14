from os import chdir,getenv,listdir
chdir(getenv('MAKEFUN_INPUT_DIR','/input'));a=listdir('.')[0]
t=open(a).read().split();o=[];p=1
while p<len(t):
 r,c=map(int,t[p:p+2]);p+=2;g='#'*(w:=c+1)+'#'.join(t[p:p+r])+'#'*w;p+=r
 s,e=map(g.find,'SE');v=f={s};d=0
 while f and e not in f:
  d+=1;f={y for x in f for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=f
 o+=str(d)if f else'-1',
open(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+a[:-2]+'out','w').write('\n'.join(o))
