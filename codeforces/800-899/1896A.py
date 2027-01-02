// Problem: A. Jagged Swaps
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1896/A
// Solved on: 2027-01-02T13:12:29.879Z

import sys
from collections import Counter
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    print("YES" if arr[0] == 1 else "NO")



# t = 1
t = int(input())
for _ in range(t):
    solve()