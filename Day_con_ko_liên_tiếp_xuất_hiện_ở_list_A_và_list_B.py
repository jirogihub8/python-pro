# DAYCON.py

FI = "DAYCON.INP"
FO = "DAYCON.OUT"
MAXN = 101

# ================= READ DATA =================
with open(FI, "r") as f:
    N = int(f.readline())
    A = [0] + list(map(int, f.readline().split()))
    M = int(f.readline())
    B = [0] + list(map(int, f.readline().split()))

# ================= DP LCS =================
L = [[0] * (M + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(1, M + 1):
        if A[i] == B[j]:
            L[i][j] = L[i - 1][j - 1] + 1
        else:
            L[i][j] = max(L[i - 1][j], L[i][j - 1])

# ================= TRACE BACK =================
i, j = N, M
LA = []
LB = []

while i > 0 and j > 0:
    if A[i] == B[j]:
        LA.append(i)
        LB.append(j)
        i -= 1
        j -= 1
    elif L[i - 1][j] > L[i][j - 1]:
        i -= 1
    else:
        j -= 1

LA.reverse()
LB.reverse()

# ================= WRITE DATA =================
with open(FO, "w") as f:
    # Độ dài LCS
    f.write(str(L[N][M]) + "\n")

    # In dãy con chung
    for idx in LA:
        f.write(str(A[idx]) + " ")
    f.write("\n")

    # Vị trí trong A
    for idx in LA:
        f.write(str(idx) + " ")
    f.write("\n")

    # Vị trí trong B
    for idx in LB:
        f.write(str(idx) + " ")
