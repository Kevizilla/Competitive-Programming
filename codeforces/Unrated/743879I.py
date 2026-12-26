// Problem: I - Shrinking Number
// Platform: codeforces
// Contest: Contest-743879
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/743879/submission/403690626
// Solved on: 2026-12-26T12:53:29.776Z

import sys

input = sys.stdin.readline


def solve():
    n = input().strip()
    while len(n) > 1:
        l = list(n)
        n = str(sum(int(i) for i in l))
    print(n)


# t = 1
t = int(input())
for _ in range(t):
    solve()
