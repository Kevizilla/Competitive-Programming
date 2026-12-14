// Problem: N - Ski Resort
// Platform: codeforces
// Contest: Contest-741245
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/741245/submission/402203816
// Solved on: 2026-12-14T20:06:17.153Z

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