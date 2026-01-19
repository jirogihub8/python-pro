def LIS_sequence_segtree(a):
    # Nén giá trị (coordinate compression)
    sorted_vals = sorted(set(a))
    compress = {v: i + 1 for i, v in enumerate(sorted_vals)}
    n_vals = len(sorted_vals)
    
    # Segment Tree lưu (length, index) - LIS dài nhất và index cuối
    tree = [(0, -1)] * (4 * n_vals)
    parent = [-1] * len(a)
    
    def update(node, l, r, pos, val):
        if l == r:
            if val[0] > tree[node][0]:
                tree[node] = val
            return
        mid = (l + r) // 2
        if pos <= mid:
            update(2*node, l, mid, pos, val)
        else:
            update(2*node+1, mid+1, r, pos, val)
        tree[node] = max(tree[2*node], tree[2*node+1])
    
    def query(node, l, r, ql, qr):
        if qr < l or ql > r:
            return (0, -1)
        if ql <= l and r <= qr:
            return tree[node]
        mid = (l + r) // 2
        return max(query(2*node, l, mid, ql, qr),
                   query(2*node+1, mid+1, r, ql, qr))
    
    for i, x in enumerate(a):
        compressed = compress[x]
        # Query LIS tốt nhất với giá trị < x
        best_len, best_idx = query(1, 1, n_vals, 1, compressed - 1)
        new_len = best_len + 1
        parent[i] = best_idx
        # Update vị trí x với LIS mới
        update(1, 1, n_vals, compressed, (new_len, i))
    
    # Tìm LIS dài nhất
    max_len, last_idx = query(1, 1, n_vals, 1, n_vals)
    
    # Reconstruct
    lis = []
    k = last_idx
    while k != -1:
        lis.append(a[k])
        k = parent[k]
    lis.reverse()
    return lis

# TEST
a = [10, 9, 2, 5, 3, 7, 101, 18]
print(LIS_sequence_segtree(a))  # [2, 3, 7, 18] hoặc [2, 5, 7, 18]