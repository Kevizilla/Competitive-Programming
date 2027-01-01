// Problem: D1. Hyperspace Jump (easy)
// Platform: codeforces
// Contest: 1400
// Rating/Difficulty: 1400
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/958/D1
// Solved on: 2027-01-01T07:11:19.922Z

import sys
from math import isqrt
from bisect import bisect_left

input = sys.stdin.readline

def parse(x:str) -> float:
    c = int(x[x.index("/")+1:])
    a = int(x[:x.index("+")])
    b = int(x[x.index("+")+1:x.index(")")])
    return (a+ b)/c


def solve():
    n = int(input())
    log = {}
    q = []

    for _ in range(n):
        s = input().lstrip("(")
        cur = parse(s)
        log[cur] = log.get(cur,0) + 1
        q.append(cur)

    print(*[log[q] for q in q])

t = 1
# t = int(input())
for _ in range(t):
    solve()