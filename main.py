import os
from bisect import*
p='/input/';f=os.listdir(p)[0]
w=open('/output/'+f[:-2]+'out','w')
for l in[*open(p+f)][2::2]:
 d=[]
 for x in map(int,l.split()):i=bisect(d,x-1);d[i:i+1]=[x]
 print(len(d),file=w)
