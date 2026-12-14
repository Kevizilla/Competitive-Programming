// Problem: A. Police Recruits
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/427/A
// Solved on: 2026-12-14T11:03:44.986Z

n = int(input())
arr = list(map(int, input().split()))
ans = 0

cur = 0
for i in arr:
    cur += i
    if cur < 0:
        ans += 1
        cur = 0

print(ans)
