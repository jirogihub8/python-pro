a = list(map(int,input().split()))
k = int(input())
n = len(a)

l = 0
s = 0

for r in range(n):
    s += a[r]
    while s > k:
        s -= a[l]
        l += 1
    if s == k:
        print(l, r)
        break
