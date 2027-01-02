// Problem: B. Divan and a New Project
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1614/B
// Solved on: 2027-01-02T11:11:15.707Z

import sys
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    index_order = sorted(range(n), key=lambda x: -arr[x])
    ans = [0] * n
    dist = 0

    pos = 1
    for i in index_order:
        ans[i] = pos
        dist += arr[i] * abs(pos) * 2

        if pos > 0:
            pos = -pos
        else:
            pos = -pos + 1

    print(dist)
    print(0, *ans)

# t = 1
t = int(input())
for _ in range(t):
    solve()