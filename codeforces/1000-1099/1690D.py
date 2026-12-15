// Problem: 1690D - Black and White Stripe
// Platform: codeforces
// Contest: Contest-1690
// Rating/Difficulty: 1000
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1690/submission/1690
// Solved on: 2026-12-15T09:07:35.088Z

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()
    ans = float('-inf')

    prefix = [0]
    for i in s:
        if i == "B":
            prefix.append(prefix[-1] + 1)
        else:
            prefix.append(prefix[-1])

    l = 1
    r = k

    while r <= n:
        cur = prefix[r] - prefix[l - 1]
        ans = max(ans, cur)
        r += 1
        l += 1

    print(k-ans)
