// Problem: D. Friends and the Restaurant
// Platform: codeforces
// Contest: 1200
// Rating/Difficulty: 1200
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1729/D
// Solved on: 2027-01-02T10:26:57.369Z

import sys
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    spend = list(map(int, input().split()))
    money = list(map(int, input().split()))
    diff = [i-j for i,j in zip(money, spend)]
    diff.sort()
    ans = 0

    l, r = 0, n-1
    while l < r:
        if diff[l] + diff[r] >= 0:
            ans += 1
            l += 1
            r -= 1
        else:
            l += 1
    print(ans)



# t = 1
t = int(input())
for _ in range(t):
    solve()