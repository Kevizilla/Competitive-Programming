// Problem: A. Fox And Snake
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/510/A
// Solved on: 2026-12-22T18:03:04.177Z

n, m = map(int, input().split())
for i in range(n):
    if i % 2 == 0:
        print("#" * m)
    elif i % 4 == 1:
        print("." * (m - 1) + "#")
    else:
        print("#" + "." * (m - 1))