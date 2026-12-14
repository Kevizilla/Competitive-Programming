// Problem: M - Fence
// Platform: codeforces
// Contest: Contest-741245
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/741245/submission/402199215
// Solved on: 2026-12-14T19:13:49.407Z

from itertools import accumulate

n, k = map(int, input().split())
arr = list(map(int, input().split()))

prefix = list(accumulate(arr, initial=0))
l = 1
r = k
ans = 0
minimum_height = float('inf')

while r < n+1:
    cur_height = prefix[r] - prefix[l-1]
    if cur_height < minimum_height:
        minimum_height = cur_height
        ans = l
    l += 1
    r += 1
print(ans)
