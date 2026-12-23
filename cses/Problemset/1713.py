// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19679554/
// Solved on: 2026-12-23T07:19:08.722Z

t = int(input())

for _ in range(t):
    n = int(input())
    c = 0
    root = int(n ** 0.5)

    for i in range(1, root + 1):
        if n % i == 0:
            c += 2

    if root * root == n:
        c -= 1

    print(c)