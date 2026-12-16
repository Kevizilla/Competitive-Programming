// Problem: 1501B - Napoleon Cake
// Platform: codeforces
// Contest: Contest-1501
// Rating/Difficulty: 900
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1501/submission/1501
// Solved on: 2026-12-16T10:03:16.324Z

from itertools import accumulate

t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    ans = [0] * n

    cur = 0
    for i in arr:
        cur += 1
        start = max(0, cur - i)
        end = cur

        ans[end-1] += 1
        if start < n:
            ans[start] -= 1

    ans = list(accumulate(ans))
    print(*[0 if i > 0 else 1 for i in ans])
