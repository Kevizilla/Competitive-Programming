// Problem: A. Road To Zero
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1342/A
// Solved on: 2027-01-02T05:55:32.092Z

import sys
from itertools import accumulate
from math import isqrt
from bisect import bisect_left

input = sys.stdin.readline


def solve():
    x, y = map(int, input().split())
    a, b = map(int, input().split())
    tag = True if 2 * a > b else False
    ans = 0

    #case1
    if x > 0 and y < 0 or not tag:
        print(a * (x + y))
        return

    ans += b * min(x, y)
    ans += a * (max(x, y) - min(x, y))

    print(ans)

# t = 1
t = int(input())
for _ in range(t):
    solve()