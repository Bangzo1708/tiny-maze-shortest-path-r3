import re,glob;f,=glob.glob('/input/*');o=open('/output'+f[6:-2]+'out','w')
for g in re.split(' .*\n',open(f).read())[1:]:
 h=g.find;w=h('\n')+1;g+='#'*w;d={h('S'):0};q=[*d]
 for x in q:
  for n in-1,1,-w,w:
   if g[n:=x+n]in'.SE'and n not in d:d[n]=d[x]+1;q+=n,
 print(d.get(h('E'),-1),file=o)