import os,bisect
b=open('/output/'+os.listdir('/input')[0][:-2]+'out','w')
c=map(int,open('/input/'+os.listdir('/input')[0]).read().split())
for i in range(next(c)):
 t=[]
 for i in range(next(c)):t[(i:=bisect.bisect_left(t,x)):i+1]=[x:=next(c)]
 print(len(t),file=b)