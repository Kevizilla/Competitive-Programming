// Problem: A. Insomnia cure
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/148/A
// Solved on: 2026-12-22T18:00:20.077Z

k = int(input())
l = int(input())
m = int(input())
n = int(input())
d = int(input())
print(sum(1 for i in range(1, d + 1) if i % k == 0 or i % l == 0 or i % m == 0 or i % n == 0))