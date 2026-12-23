// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19680578/
// Solved on: 2026-12-23T09:57:48.504Z

n = int(input())

s = [0] * (n+1)

for i in range(1, n+1):
    for j in range(i, n+1, i):
        s[j] += i

print(sum(s))
