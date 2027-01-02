// Problem: A. Don't Try to Count
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1881/A
// Solved on: 2027-01-02T13:33:00.828Z

import sys
from collections import Counter
from math import isqrt

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    a = input().strip()
    b = input().strip()
    c = 0

    if b in a:
        print(c)
        return

    while n < m:
        a *= 2
        n *= 2
        c += 1

    if b in a:
        print(c)
        return
    a *= 2
    c += 1
    if b in a:
        print(c)
        return
    print(-1)


# t = 1
t = int(input())
for _ in range(t):
    solve()