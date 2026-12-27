// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19712751/
// Solved on: 2026-12-27T11:12:40.631Z

import sys
from collections import Counter
from itertools import accumulate

input = sys.stdin.readline

def solve():
    n = int(input())
    while n != 1:
        print(n, end=' ')
        if n % 2 == 0:
            n //= 2
        else:
            n *= 3
            n += 1
    print(n)


t = 1
# t = int(input())
for _ in range(t):
    solve()
