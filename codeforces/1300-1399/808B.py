// Problem: 808B - Average Sleep Time
// Platform: codeforces
// Contest: Contest-808
// Rating/Difficulty: 1300
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/808/submission/808
// Solved on: 2026-12-15T09:23:58.223Z

from itertools import accumulate

n, k = map(int, input().split())
arr = list(map(int, input().split()))

prefix = list(accumulate(arr, initial=0))

l = 1
r = k
summ = 0

while r <= n:
    summ += prefix[r] - prefix[l-1]
    l += 1
    r += 1

ans = summ / (n - k + 1)
print(f"{ans:.6f}")
