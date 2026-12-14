// Problem: 1296B - Food Buying
// Platform: codeforces
// Contest: Contest-1296
// Rating/Difficulty: 900
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1296/submission/1296
// Solved on: 2026-12-14T05:28:19.789Z

from collections import Counter

t = int(input())

for _ in range(t):
    n = int(input())
    remaining = n
    ans = 0
    while remaining >= 10:
        x = remaining // 10
        ans += 10 * x
        remaining = remaining % 10 + x
    ans += remaining

    print(ans)
