// Problem: A. New Year and Hurry
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/750/A
// Solved on: 2026-12-29T16:26:22.234Z

n, k = map(int, input().split())
left = 240 - k
t = 0
c = 0
for i in range(1, n + 1):
    t += 5 * i
    if t <= left:
        c += 1
    else:
        break
print(c)