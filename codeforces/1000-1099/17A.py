// Problem: A. Noldbach problem
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/17/A
// Solved on: 2026-12-28T17:22:13.499Z

import sys
from itertools import accumulate
from math import isqrt

MOD = 10 ** 9 + 7
input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())

    primes = set(range(2, n+1))
    for i in range(2, isqrt(n)+1):
        if i in primes:
            for j in range(i**2, n+1, i):
                primes.discard(j)

    ans = 0
    l = len(primes)
    primes_list = list(primes)
    for i in range(l-1):
        cur = primes_list[i] + primes_list[i+1] + 1
        if cur <= n:
            if cur in primes:
                ans += 1
                if ans >= k:
                    print("YES")
                    return
        else:
            break
    if ans >= k:
        print("YES")
    else:
        print("NO")


t = 1
for _ in range(t):
    solve()