// Problem: B. Chemistry
// Platform: codeforces
// Contest: 900
// Rating/Difficulty: 900
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1883/B
// Solved on: 2027-01-02T11:32:26.186Z

import sys
from collections import Counter
from math import isqrt

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    s = input().strip()
    fq = Counter(s)
    odd = sum(v % 2 for v in fq.values())

    print("YES" if odd <= k + 1 else "NO")


# t = 1
t = int(input())
for _ in range(t):
    solve()