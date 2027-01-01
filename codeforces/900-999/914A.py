// Problem: A. Perfect Squares
// Platform: codeforces
// Contest: 900
// Rating/Difficulty: 900
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/914/A
// Solved on: 2027-01-01T11:31:19.646Z

import sys
from itertools import accumulate
from math import isqrt
from bisect import bisect_left

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    for i in sorted(arr, reverse=True):
        if isqrt(abs(i))**2 != i:
            print(i)
            return


t = 1
# t = int(input())
for _ in range(t):
    solve()