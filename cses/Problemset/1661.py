// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19750352/
// Solved on: 2027-01-01T10:26:46.066Z

import sysfrom itertools import accumulatefrom math import isqrt MOD = 10 ** 9 + 7input = sys.stdin.readline  def solve():    n, target = map(int, input().split())    arr = list(map(int, input().split()))    ans = 0     fq = {0:1}     prefix = 0    for i in arr:        prefix += i        required = prefix - target        ans += fq.get(required, 0)        fq[prefix] = fq.get(prefix,0) + 1     print(ans)  t = 1# t = int(input())for _ in range(t):    solve()