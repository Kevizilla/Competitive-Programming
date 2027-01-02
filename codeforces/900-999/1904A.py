// Problem: A. Forked!
// Platform: codeforces
// Contest: 900
// Rating/Difficulty: 900
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1904/A
// Solved on: 2027-01-02T11:20:47.611Z

import sys
from math import isqrt

input = sys.stdin.readline


def solve():
    a, b = map(int, input().split())
    xk, yk = map(int, input().split())
    xq, yq = map(int, input().split())

    moves = [
        (a, b), (a, -b),
        (-a, b), (-a, -b),
        (b, a), (b, -a),
        (-b, a), (-b, -a)
    ]

    king = set()
    queen = set()

    for dx, dy in moves:
        king.add((xk + dx, yk + dy))
        queen.add((xq + dx, yq + dy))

    print(len(king & queen))

# t = 1
t = int(input())
for _ in range(t):
    solve()