// Problem: 1829B - Blank Space
// Platform: codeforces
// Contest: Contest-1829
// Rating/Difficulty: 800
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1829/submission/1829
// Solved on: 2026-12-15T09:09:57.500Z

t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    ans = float('-inf')

    l, r = 0, 0

    while r < n:
        if arr[r] == 0:
            r += 1
        else:
            r += 1
            l = r
        cur = r-l
        ans = max(ans, cur)

    print(ans)
