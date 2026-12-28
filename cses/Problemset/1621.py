// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19724379/
// Solved on: 2026-12-28T17:44:32.137Z

import sys
from itertools import accumulate
from math import isqrt

MOD = 10 ** 9 + 7
input = sys.stdin.readline


def solve():
    n = int(input())
    arr = set(map(int, input().split()))
    print(len(arr))


t = 1
for _ in range(t):
    solve()