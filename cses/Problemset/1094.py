// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19712848/
// Solved on: 2026-12-27T11:24:52.255Z

import sys

input = sys.stdin.readline

def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    ans = 0

    for i in range(1, n):
        if arr[i] < arr[i - 1]:
            ans += arr[i - 1] - arr[i]
            arr[i] = arr[i - 1]

    print(ans)

t = 1
for _ in range(t):
    solve()