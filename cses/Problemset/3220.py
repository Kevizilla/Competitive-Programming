// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19649642/
// Solved on: 2026-12-19T17:10:33.301Z

n, k = map(int, input().split())
x, a, b, c = map(int, input().split())

prefix = [0] * (n + 1)

for i in range(1, n + 1):
    prefix[i] = prefix[i-1] + x
    x = (a * x + b) % c

ans = 0

for i in range(k, n + 1):
    ans ^= prefix[i] - prefix[i-k]

print(ans)