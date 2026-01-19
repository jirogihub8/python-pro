a = list(map(int,input().split()))
k = int(input())
n = len(a)

prefix = 0
pos = {0: -1}

for i in range(n):
    prefix += a[i]
    if prefix - k in pos:
        print(pos[prefix - k] + 1, i)
        break
    if prefix not in pos:
        pos[prefix] = i
