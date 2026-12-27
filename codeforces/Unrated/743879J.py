// Problem: J - Exact Sum Pieces
// Platform: codeforces
// Contest: Contest-743879
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/743879/submission/403792786
// Solved on: 2026-12-27T08:49:20.762Z

import sys
from collections import Counter
from itertools import accumulate

input = sys.stdin.readline

def solve():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    ans = 0

    fq = {0:1}
    cur = 0
    for i in arr:
        cur += i
        required = cur - k
        ans += fq.get(required, 0)
        fq[cur] = fq.get(cur, 0) + 1

    print(ans)



t = 1
# t = int(input())
for _ in range(t):
    solve()