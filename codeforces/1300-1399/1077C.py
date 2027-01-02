// Problem: C. Good Array
// Platform: codeforces
// Contest: 1300
// Rating/Difficulty: 1300
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1077/C
// Solved on: 2027-01-02T10:09:56.724Z

import sys
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    s = sum(arr)
    sec_maxi, maxi = sorted(arr)[-2:]
    ans = []

    for i, num in enumerate(arr):
        if num != maxi:
            cur_sum = s - num - maxi
            if cur_sum == maxi:
                ans.append(i+1)
        else:
            cur_sum = s - maxi - sec_maxi
            if cur_sum == sec_maxi:
                ans.append(i+1)

    if ans:
        print(len(ans))
        print(*ans)
    else:
        print(0)


t = 1
# t = int(input())
for _ in range(t):
    solve()