// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19712704/
// Solved on: 2026-12-27T11:06:29.144Z

import sysfrom collections import Counterfrom itertools import accumulate input = sys.stdin.readline def solve():    n = int(input())    arr = set(map(int, input().split()))    for i in range(1, 2 * 10 ** 5 + 1):        if i not in arr:            print(i)            return  t = 1# t = int(input())for _ in range(t):    solve()