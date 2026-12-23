// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19679634/
// Solved on: 2026-12-23T07:33:13.677Z

maxi = 10 ** 6
divisors = [0] * (maxi + 1)

for i in range(1, maxi + 1):
    for j in range(i, maxi + 1, i):
        divisors[j] += 1

n = int(input())
for _ in range(n):
    x = int(input())
    print(divisors[x])
