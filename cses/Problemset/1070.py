// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19713022/
// Solved on: 2026-12-27T11:58:03.639Z

import sys

input = sys.stdin.readline

def solve():
    n = int(input())
    if 1 < n < 4:
        print("NO SOLUTION")
        return

    l = (n + 1)//2 - 1
    r = (n + 1)//2 + 1

    while l > 0:
        print(l, end=" ")
        print(r, end=" ")
        l -= 1
        r += 1
    print((n+1)//2, end=" ")
    if n % 2 == 0:
        print(n)


t = 1
for _ in range(t):
    solve()