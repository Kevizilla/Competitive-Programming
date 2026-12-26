// Problem: A - Zeros to the Back
// Platform: codeforces
// Contest: Contest-743879
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/743879/submission/403675380
// Solved on: 2026-12-26T09:56:58.881Z

import sys
from collections import Counter
from itertools import combinations

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    c = 0
    for i in arr:
        if i != 0:
            print(i, end=' ')
        else:
            c += 1
    print(*[0] * c)




t = 1
# t = int(input())
for _ in range(t):
    solve()