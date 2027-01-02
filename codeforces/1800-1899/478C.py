// Problem: C. Table Decorations
// Platform: codeforces
// Contest: 1800
// Rating/Difficulty: 1800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/478/C
// Solved on: 2027-01-02T07:08:34.770Z

import sys

input = sys.stdin.readline


def solve():
    r, g, b = map(int, input().split())
    total = r + g + b
    print(min(total//3, total-max(r, g, b)))


t = 1
# t = int(input())
for _ in range(t):
    solve()