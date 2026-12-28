// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19724403/
// Solved on: 2026-12-28T17:46:33.996Z

import sys def solve():    n = int(sys.stdin.readline())    arr = list(map(int, sys.stdin.readline().split()))     arr.sort()     ans = 1    for i in range(1, n):        if arr[i] != arr[i-1]:            ans += 1     print(ans) solve()