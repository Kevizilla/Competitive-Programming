// Problem: E. Scuza
// Platform: codeforces
// Contest: 1200
// Rating/Difficulty: 1200
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1742/E
// Solved on: 2026-12-22T19:47:45.348Z

from bisect import bisect_right
from itertools import accumulate

t = int(input())

for _ in range(t):
    n, q = map(int, input().split())
    arr = list(map(int, input().split()))
    questions = list(map(int, input().split()))

    prefix_sum = list(accumulate(arr))
    prefix_max = list(accumulate(arr, max))

    for k in questions:
        idx = bisect_right(prefix_max, k)

        ans = prefix_sum[idx - 1] if idx > 0 else 0
        print(ans, end=" ")
    print()