// Problem: A. Theatre Square
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1/A
// Solved on: 2026-11-30T06:44:07.709Z

from math import ceil

n, m, a = map(int, input().split())

print(ceil(n / a) * ceil(m / a))