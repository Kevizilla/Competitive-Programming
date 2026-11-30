// Problem: A. Theatre Square
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1/A
// Solved on: 2026-11-30T06:41:09.274Z

from math import ceil

n, m, a = map(int, input().split())

x = max(n, m)
y = min(n, m)

ans = ceil(x / a)
if y > a:
    ans *= ceil(y / a)
print(ans)
