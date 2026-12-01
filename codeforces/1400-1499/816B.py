// Problem: B. Karen and Coffee
// Platform: codeforces
// Contest: 1400
// Rating/Difficulty: 1400
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/816/B
// Solved on: 2026-12-01T09:37:41.325Z

from itertools import accumulate
n, minimum_suggestions, q = map(int, input().split())

optimal_temps = [0] * 200002
for _ in range(n):
    l, r = map(int, input().split())
    optimal_temps[l] += 1
    optimal_temps[r+1] -= 1

x = accumulate(optimal_temps)

prefix = []
cur = 1 if optimal_temps[0] >= minimum_suggestions else 0
for i in x:
    if i >= minimum_suggestions:
        prefix.append(cur + 1)
        cur += 1
    else:
        prefix.append(cur)

for _ in range(q):
    l, r = map(int, input().split())
    x = prefix[r]
    y = prefix[l-1]
    print(x - y)


