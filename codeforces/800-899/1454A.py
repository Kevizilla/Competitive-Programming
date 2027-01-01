// Problem: A. Special Permutation
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1454/A
// Solved on: 2027-01-01T06:54:15.844Z


t = int(input())

for _ in range(t):
    n = int(input())
    p = list(range(2, n + 1)) + [1]
    print(*p)
