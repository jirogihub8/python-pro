def coordinate_compress(a):
    vals = sorted(set(a))
    comp = {}
    for i in range(len(vals)):
        comp[vals[i]] = i
    return vals, comp


def build_segment_tree(m):
    size = 1
    while size < m:
        size = size * 2
    tree_dp = [0] * (2 * size)
    tree_idx = [-1] * (2 * size)
    return size, tree_dp, tree_idx


def update(tree_dp, tree_idx, size, pos, dp_val, idx):
    pos = pos + size
    if dp_val > tree_dp[pos]:
        tree_dp[pos] = dp_val
        tree_idx[pos] = idx
    pos = pos // 2
    while pos > 0:
        left = pos * 2
        right = pos * 2 + 1
        if tree_dp[left] >= tree_dp[right]:
            tree_dp[pos] = tree_dp[left]
            tree_idx[pos] = tree_idx[left]
        else:
            tree_dp[pos] = tree_dp[right]
            tree_idx[pos] = tree_idx[right]
        pos = pos // 2


def query(tree_dp, tree_idx, size, l, r):
    best_dp = 0
    best_idx = -1
    l = l + size
    r = r + size
    while l <= r:
        if l % 2 != 0:
            if tree_dp[l] > best_dp:
                best_dp = tree_dp[l]
                best_idx = tree_idx[l]
            l = l + 1
        if r % 2 == 0:
            if tree_dp[r] > best_dp:
                best_dp = tree_dp[r]
                best_idx = tree_idx[r]
            r = r - 1
        l = l // 2
        r = r // 2
    return best_dp, best_idx


def reconstruct_lis(a, prev, end_pos):
    lis = []
    cur = end_pos
    while cur != -1:
        lis.append(a[cur])
        cur = prev[cur]
    lis.reverse()
    return lis


def LIS_with_path(a):
    n = len(a)

    vals, comp = coordinate_compress(a)
    size, tree_dp, tree_idx = build_segment_tree(len(vals))

    dp = [0] * n
    prev = [-1] * n
    best_len = 0
    best_pos = -1

    for i in range(n):
        pos = comp[a[i]]
        best_dp, best_idx = query(tree_dp, tree_idx, size, 0, pos - 1)
        dp[i] = best_dp + 1
        prev[i] = best_idx
        update(tree_dp, tree_idx, size, pos, dp[i], i)
        if dp[i] > best_len:
            best_len = dp[i]
            best_pos = i

    # ===== Truy vết LIS =====

    print("mảng a:",'\n',a)
    print("vals:",'\n',vals)
    print("comp:",'\n',comp)
    
    print("dp:",'\n',dp)
    print("prev:",'\n',prev)
    print("tree_dp:",'\n',tree_dp)
    print("tree_idx:",'\n',tree_idx)
    lis = []
    cur = best_pos
    while cur != -1:
        lis.append(a[cur])
        cur = prev[cur]
    lis.reverse()
    print(best_len)
    for i in lis:
        print(i,end=' ')
a = [3, 1, 2, 1, 8, 5, 6]
LIS_with_path(a)


