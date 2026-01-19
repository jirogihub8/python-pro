a = list(map(int,input().split()))
k = int(input())
n = len(a)

prefix = 0
pos = {0: -1}
best = 0
L = R = -1

for i in range(n):
    prefix += a[i]
    if prefix - k in pos:
        l = pos[prefix - k] + 1
        if i - l + 1 > best:
            best = i - l + 1
            L = l
            R = i
    if prefix not in pos:
        pos[prefix] = i

print(best, L, R)
