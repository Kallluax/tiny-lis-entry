import os, bisect
b = open('/output/'+os.listdir('/input')[0][:-2]+'out', 'w')
c = map(int, open('/input/'+os.listdir('/input')[0]).read().split())
for n in range(next(c)):
    x = []
    for n in range(next(c)): x[(n:=bisect.bisect_left(x, y)):n+1] = [y:=next(c)]
    print(len(x), file = b)
