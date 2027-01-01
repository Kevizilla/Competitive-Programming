// Problem: A. Kevin and Arithmetic
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/2061/A
// Solved on: 2027-01-01T12:02:31.875Z

import sys
from itertools import accumulate
from math import isqrt
from bisect import bisect_left

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    s = 0
    ans = 0
    found_even = False

    for i in arr:
        if i % 2 == 0:
            found_even = True
        else:
            ans += 1

    if not found_even:
        print(ans - 1)
    else:
        print(ans + 1)


# t = 1
t = int(input())
for _ in range(t):
    solve()