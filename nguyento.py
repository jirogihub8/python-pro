def primes_in_range(n):
    L = n
    R = n + 10**6

    # 1. Sàng các số nguyên tố <= sqrt(R)
    import math
    limit = int(math.isqrt(R)) + 1
    is_prime_small = [True] * (limit + 1)
    is_prime_small[0] = is_prime_small[1] = False

    for i in range(2, int(limit**0.5) + 1):
        if is_prime_small[i]:
            for j in range(i * i, limit + 1, i):
                is_prime_small[j] = False

    small_primes = [i for i in range(2, limit + 1) if is_prime_small[i]]

    # 2. Sàng đoạn [L, R]
    size = R - L + 1
    is_prime = [True] * size

    if L == 1:
        is_prime[0] = False

    for p in small_primes:
        # bội đầu tiên của p trong [L, R]
        start = max(p * p, ((L + p - 1) // p) * p)
        for x in range(start, R + 1, p):
            is_prime[x - L] = False

    # 3. In / trả về kết quả
    result = []
    for i in range(size):
        if is_prime[i]:
            result.append(L + i)

    return result
