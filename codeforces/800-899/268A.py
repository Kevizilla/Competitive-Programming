// Problem: A. Games
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/268/A
// Solved on: 2026-12-26T15:04:15.063Z

n = int(input())
t = [tuple(map(int, input().split())) for _ in range(n)]
print(sum(1 for i in range(n) for j in range(n) if i != j and t[i][0] == t[j][1]))