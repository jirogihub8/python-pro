a = list(map(int,input().split()))
n = len(a)

cur = a[0]
best = a[0]
start = 0
l = r = 0

for i in range(1, n):
    if cur + a[i] < a[i]:
        cur = a[i]
        start = i
    else:
        cur += a[i]

    if cur > best:
        best = cur
        l = start
        r = i

print(best, l, r)
