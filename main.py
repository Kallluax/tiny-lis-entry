import glob,bisect as b
f=glob.glob('/input/*.in')[0]
s=map(int,open(f).read().split());n=next
w=open(f'/output/{f[7:-2]}out','w')
for _ in[0]*n(s):
 a=[]
 for _ in[0]*n(s):j=b.bisect_left(a,x:=n(s));a[j:j+1]=x,
 print(len(a),file=w)
