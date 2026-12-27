// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19713182/
// Solved on: 2026-12-27T12:28:38.544Z

import sys

input = sys.stdin.readline

def solve():
    n = int(input())
    s = n * (n + 1) // 2

    if s % 2 == 1:
        print("NO")
        return
    a = set()
    b = set()

    temp = s//2
    x = n
    while temp > x:
        a.add(x)
        temp -= x
        x -= 1
    a.add(temp)

    for i in range(1, n):
        if i not in a:
            b.add(i)

    print("YES")
    print(len(a))
    print(*a)
    print(len(b))
    print(*b)

t = 1
for _ in range(t):
    solve()
