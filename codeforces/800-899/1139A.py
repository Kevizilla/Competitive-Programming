// Problem: 1139A - Even Substrings
// Platform: codeforces
// Contest: Contest-1139
// Rating/Difficulty: 800
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1139/submission/1139
// Solved on: 2026-12-14T11:55:52.150Z

n = int(input())
s = input()
ans = 0

l = 0
for i in s:
    l += 1
    if int(i) % 2 == 0:
        ans += l

print(ans)
