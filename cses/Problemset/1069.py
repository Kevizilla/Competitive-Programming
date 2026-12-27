// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19712790/
// Solved on: 2026-12-27T11:19:25.452Z

import sysfrom collections import Counterfrom itertools import accumulate input = sys.stdin.readline def solve():    s = input()    l = 0    r = 0    n = len(s)    ans = 0     while r < n:        if s[r] == s[l]:            r += 1            ans = max(ans, r - l)        else:            l = r            r += 1     print(ans) t = 1# t = int(input())for _ in range(t):    solve()