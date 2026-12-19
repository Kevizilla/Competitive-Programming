// Problem: 705A - Hulk
// Platform: codeforces
// Contest: Contest-705
// Rating/Difficulty: 800
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/705/submission/705
// Solved on: 2026-12-19T15:52:03.803Z

n = int(input())
parts = ["I hate" if i % 2 == 0 else "I love" for i in range(n)]
print(" that ".join(parts) + " it")
