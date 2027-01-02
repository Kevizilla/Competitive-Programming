// Problem: A. Cover in Water
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1900/A
// Solved on: 2027-01-02T09:37:10.983Z

import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    s = input()
    if "..." in s:
        print(2)
    else:
        print(s.count("."))



# t = 1
t = int(input())
for _ in range(t):
    solve()