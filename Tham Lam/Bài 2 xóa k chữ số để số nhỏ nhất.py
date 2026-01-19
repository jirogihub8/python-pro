a=1432219
k=3
b=[]
for i in str(a):
    while len(b)!=0 and int(b[-1])>int(i) and k>0:
        b.pop()
        k-=1
    b.append(str(i))
while k!=0:
    b.pop()
    k-=1
print(''.join(b))
