a = list(map(int,input().split()))
k=int(input())

prefix = 0
cnt = 0
mp = {0: 1}

for x in a:
    prefix += x
    cnt += mp.get(prefix - k, 0)
    mp[prefix] = mp.get(prefix, 0) + 1

print(cnt)
