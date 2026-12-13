from glob import*
p=glob('/input/*')[0]
a=open(p).read().split()[1:][::-1]
o=''
while a:
 r,c=int(a.pop()),int(a.pop());g='\n'.join(a[-r:]+['#'*c]);a=a[:-r];I=g.index;d={I('S'):0};q=[*d]
 for x in q:
  for y in x+1,x-1,x+c+1,x-c-1:
   if g[y:y+1]>'#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=f"{d.get(I('E'),-1)}\n"
open(p.replace('in','out'),'w').write(o)