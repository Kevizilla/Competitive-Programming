// Problem: A. Range Additions
// Platform: codeforces
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/gym/739483/problem/A
// Solved on: 2026-12-09T11:01:02.644Z

from itertools import accumulate

n, q = map(int, input().split())
arr = list(map(int, input().split()))
diff_arr = [0] * n
for _ in range(q):
    l, r, k = map(int, input().split())
    diff_arr[l-1] += k
    if r != n:
        diff_arr[r] -= k
prefix = list(accumulate(diff_arr))
for x, y in zip(prefix, arr):
    print(x + y, end=" ")
