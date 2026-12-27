// Problem: A. Soft Drinking
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/151/A
// Solved on: 2026-12-27T09:42:16.001Z

n, k, l, c, d, p, nl, np_ = map(int, input().split())
print(min(k * l // nl, c * d, p // np_) // n)