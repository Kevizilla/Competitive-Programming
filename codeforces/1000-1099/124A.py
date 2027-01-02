// Problem: A. The number of positions
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/124/A
// Solved on: 2027-01-02T07:46:51.448Z

import sys

input = sys.stdin.readline


def solve():
    n, a, b = map(int, input().split())
    print(min(b + 1, n-a))


t = 1
# t = int(input())
for _ in range(t):
    solve()