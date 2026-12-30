// Problem: A. I_love_%username%
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/155/A
// Solved on: 2026-12-30T15:53:30.995Z

n = int(input())
a = list(map(int, input().split()))
best = worst = a[0]
cnt = 0
for x in a[1:]:
    if x > best:
        best = x
        cnt += 1
    elif x < worst:
        worst = x
        cnt += 1
print(cnt)
