// Problem: B - Kefa and First Steps
// Platform: codeforces
// Contest: Contest-741245
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/741245/submission/402094266
// Solved on: 2026-12-14T10:51:20.700Z

n = int(input())
arr = list(map(int, input().split()))

l = 0
r = 0
ans = 1
while r < n-1:
    if arr[r+1] >= arr[r]:
        r += 1
    else:
        r += 1
        l = r
    cur_length = r-l+1
    ans = max(ans, cur_length)
print(ans)
