// Problem: D. The 67th OEIS Problem
// Platform: codeforces
// Contest: 1100
// Rating/Difficulty: 1100
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/2218/D
// Solved on: 2027-01-01T12:19:21.500Z

import sys
input = sys.stdin.readline


def solve():
    n = int(input())

    limit = 104729
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False

    primes = [i for i in range(2, limit + 1) if is_prime[i]]


    a = [primes[0]]

    for i in range(n - 1):
        a.append(primes[i] * primes[i + 1])


    print(*a)


t = int(input())
for _ in range(t):
    solve()