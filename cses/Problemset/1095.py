// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19724765/
// Solved on: 2026-12-28T18:26:35.381Z

import sys
from itertools import accumulate
from math import isqrt


MOD = 10 ** 9 + 7
input = sys.stdin.readline


def solve():
    a, b = map(int, input().split())
    print(pow(a, b, MOD))



# t = 1
t = int(input())
for _ in range(t):
    solve()