a = list(map(int,input().split()))
k = int(input())
n = len(a)

prefix = 0
seen = {0: True}
found = False

for i in range(n):
    prefix += a[i]
    if prefix - k in seen:
        found = True
        break
    seen[prefix] = True

print("YES" if found else "NO")
