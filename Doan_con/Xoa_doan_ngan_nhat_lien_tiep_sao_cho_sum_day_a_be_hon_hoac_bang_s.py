n = int(input())
a = list(map(int,input().split()))
s = int(input())
n = len(a)

SUM = 0
for x in a:
    SUM += x

if SUM <= s:
    print(0)
else:
    K = SUM - s

    P = [0] * (n + 1)
    for i in range(n):
        P[i + 1] = P[i] + a[i]

    dq = []
    head = 0
    ans = n + 1

    for j in range(n + 1):
        while head < len(dq) and P[j] - P[dq[head]] >= K:
            length = j - dq[head]
            if length < ans:
                ans = length
            head += 1

        while len(dq) > head and P[j] <= P[dq[-1]]:
            dq.pop()

        dq.append(j)

    print(ans if ans <= n else -1)
