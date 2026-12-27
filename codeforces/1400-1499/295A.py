// Problem: 295A - Greg and Array
// Platform: codeforces
// Contest: Contest-295
// Rating/Difficulty: 1400
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/295/submission/295
// Solved on: 2026-12-27T15:14:51.131Z

import sys
from itertools import accumulate

input = sys.stdin.readline

def solve():
    n, m, k = map(int, input().split())
    arr = list(map(int, input().split()))
    operations = []

    for _ in range(m):
        operations.append(list(map(int, input().split())))

    operation_diff_arr = [0] * m

    for _ in range(k):
        l, r = map(int, input().split())
        operation_diff_arr[l-1] += 1
        if r != m:
            operation_diff_arr[r] -= 1
    operation_diff_arr = list(accumulate(operation_diff_arr))

    changes = [0] * n

    for i, (l, r, x) in enumerate(operations):
        changes[l-1] += x * operation_diff_arr[i]
        if r != n:
            changes[r] -= x * operation_diff_arr[i]

    changes = list(accumulate(changes))

    for x, y in zip(changes, arr):
        print(x + y, end=" ")



t = 1
for _ in range(t):
    solve()
