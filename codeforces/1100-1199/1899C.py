// Problem: C. Yarik and Array
// Platform: codeforces
// Contest: 1100
// Rating/Difficulty: 1100
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1899/C
// Solved on: 2027-01-02T10:36:51.654Z

import sys
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    ans = arr[0]
    par = arr[0] % 2 ^ 1
    cur = arr[0]

    for i in arr[1:]:
        if i % 2 == par:
            cur = max(i, i+cur)
            par ^= 1
        else:
            cur = i
        ans = max(ans, cur)


    print(ans)

# t = 1
t = int(input())
for _ in range(t):
    solve()