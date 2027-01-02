// Problem: A. Doremy's Paint 3
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1890/A
// Solved on: 2027-01-02T13:18:18.871Z

import sys
from collections import Counter
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    freq = Counter(arr)

    if len(freq) > 2:
        print("NO")
        return

    if len(freq) == 1:
        print("YES")
        return

    x = list(freq.values())

    if abs(x[0] - x[1]) <= 1:
        print("YES")
    else:
        print("NO")


# t = 1
t = int(input())
for _ in range(t):
    solve()