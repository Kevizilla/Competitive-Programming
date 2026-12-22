// Problem: A. Anton and Letters
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/443/A
// Solved on: 2026-12-22T17:58:21.344Z

s = input()
print(len({ch for ch in s if ch.isalpha()}))