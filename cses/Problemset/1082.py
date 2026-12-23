// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19680600/
// Solved on: 2026-12-23T10:01:46.298Z

n = int(input())
MOD = 10 ** 9 + 7

s = [0] * (n+1)
ans = 0

for i in range(1, n+1):
    for j in range(i, n+1, i):
        s[j] += i

for i in s:
    ans += i % MOD

print(ans%MOD)
