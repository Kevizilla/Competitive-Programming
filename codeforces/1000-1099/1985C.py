// Problem: 1985C - Good Prefixes
// Platform: codeforces
// Contest: Contest-1985
// Rating/Difficulty: 1000
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1985/submission/1985
// Solved on: 2026-12-19T15:44:08.650Z

t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    ans = 0
    total = 0
    maximum = float('-inf')

    for i in arr:
        total += i
        maximum = max(i, maximum)
        if total / 2 == float(maximum):
            ans += 1
    print(ans)
