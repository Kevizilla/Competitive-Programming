// Problem: B. Additions, Then Sums
// Platform: codeforces
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/gym/739483/problem/B
// Solved on: 2026-12-09T11:00:35.507Z

from itertools import accumulate

n, m, q = map(int, input().split())
arr = list(map(int, input().split()))
diff_arr = [0] * n
for _ in range(m):
    l, r, k = map(int, input().split())
    diff_arr[l-1] += k
    if r != n:
        diff_arr[r] -= k
prefix = list(accumulate(diff_arr))
final_list = []
for x, y in zip(prefix, arr):
    final_list.append(x+y)

final_prefix = [0] + list(accumulate(final_list))

for _ in range(q):
    l, r = map(int, input().split())
    print(final_prefix[r] - final_prefix[l-1])
