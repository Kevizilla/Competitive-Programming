// Problem: SHORTYR
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/problems/SHORTYR
// Solved on: 2026-12-31T04:49:41.357Z

import sys
from itertools import accumulate
from math import isqrt

MOD = 10 ** 9 + 7
input = sys.stdin.readline


def solve():
    n = input().strip()
    print(n[-2:])


t = 1
for _ in range(t):
    solve()
