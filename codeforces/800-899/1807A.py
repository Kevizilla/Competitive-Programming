// Problem: A. Plus or Minus
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1807/A
// Solved on: 2026-12-07T16:28:40.819Z

t = int(input())

for _ in range(t):
    a, b, c = map(int, input().split())
    print("+" if a + b == c else "-")
