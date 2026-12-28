// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19724658/
// Solved on: 2026-12-28T18:15:32.427Z

import sysfrom itertools import accumulatefrom math import isqrt  MOD = 10 ** 9 + 7input = sys.stdin.readline  def solve():    n, q = map(int, input().split())    arr = list(map(int, input().split()))     prefix = list(accumulate(arr, initial=0))     for _ in range(q):        l, r = map(int, input().split())        print(prefix[r] - prefix[l-1])   t = 1# t = int(input())for _ in range(t):    solve()