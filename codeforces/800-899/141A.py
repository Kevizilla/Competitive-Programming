// Problem: A. Amusing Joke
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/141/A
// Solved on: 2026-12-26T15:06:02.880Z

a = input().strip()
b = input().strip()
c = input().strip()
print("YES" if sorted(a + b) == sorted(c) else "NO")