// Problem: C. Ski Resort
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1840/C
// Solved on: 2026-11-30T12:51:07.004Z

t = int(input())

for _ in range(t):
    n, minimum_days, max_temp = map(int, input().split())
    temps = list(map(int, input().split()))
    ans = 0

    l = 0
    r = 0

    while r < n:
        if temps[r] <= max_temp:
            r += 1
        else:
            length = r - l
            if length >= minimum_days:
                ans += (length-minimum_days+1) * (length - minimum_days + 2) // 2
            r += 1
            l = r
    length = r - l
    if length >= minimum_days:
        ans += (length-minimum_days+1) * (length - minimum_days + 2) // 2
    print(ans)
