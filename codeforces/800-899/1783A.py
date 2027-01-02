// Problem: A. Make it Beautiful
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1783/A
// Solved on: 2027-01-02T13:39:26.303Z

import sys
from collections import Counter
from math import isqrt

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    if len(set(arr)) == 1:
        print("NO")
        return
    arr.sort(reverse = True)

    print("YES")
    print(arr[-1], *arr[:-1])


# t = 1
t = int(input())
for _ in range(t):
    solve()