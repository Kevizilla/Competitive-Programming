// Problem: A. Game with Integers
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1899/A
// Solved on: 2026-12-22T18:20:42.837Z

for _ in range(int(input())):
    n = int(input())
    print("Second" if n % 3 == 0 else "First")