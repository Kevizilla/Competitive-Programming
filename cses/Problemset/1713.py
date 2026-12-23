// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19679559/
// Solved on: 2026-12-23T07:20:23.841Z

import sysfrom math import isqrt input = sys.stdin.readline t = int(input()) for _ in range(t):    n = int(input())    root = isqrt(n)    c = 0     for i in range(1, root + 1):        if n % i == 0:            c += 2     if root * root == n:        c -= 1     print(c)