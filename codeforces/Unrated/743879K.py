// Problem: K - No Repeats
// Platform: codeforces
// Contest: Contest-743879
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/743879/submission/403692366
// Solved on: 2026-12-26T13:13:24.779Z

import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))

    l = 0
    r = 0
    ans = 0
    seen = set()

    while r < n:
        if arr[r] not in seen:
            seen.add(arr[r])
            ans = max(ans, r - l + 1)
            r += 1
        else:
            seen.remove(arr[l])
            l += 1

    print(ans)


t = 1
# t = int(input())
for _ in range(t):
    solve()