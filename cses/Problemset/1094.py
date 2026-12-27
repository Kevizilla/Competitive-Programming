// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19712823/
// Solved on: 2026-12-27T11:22:36.420Z

import sys
from collections import Counter
from itertools import accumulate

input = sys.stdin.readline

def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    ans = 0
    for i in range(1, n):
        dif = arr[i] - arr[i - 1]
        if dif < 0:
            ans += -dif
    print(ans)
t = 1
# t = int(input())
for _ in range(t):
    solve()