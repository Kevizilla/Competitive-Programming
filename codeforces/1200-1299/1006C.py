// Problem: C. Three Parts of the Array
// Platform: codeforces
// Contest: 1200
// Rating/Difficulty: 1200
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1006/C
// Solved on: 2027-01-01T10:46:06.965Z

import sys
from itertools import accumulate
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    l = 0
    r = n-1
    l_sum = arr[l]
    r_sum = arr[r]
    ans = 0

    while l < r:
        if l_sum > r_sum:
            r -= 1
            r_sum += arr[r]
        elif l_sum < r_sum:
            l += 1
            l_sum += arr[l]
        else:
            ans = max(ans, l_sum)
            l += 1
            r -= 1
            l_sum += arr[l]
            r_sum += arr[r]
    print(ans)

t = 1
# t = int(input())
for _ in range(t):
    solve()