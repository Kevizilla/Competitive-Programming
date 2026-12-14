// Problem: 1709B - Also Try Minecraft
// Platform: codeforces
// Contest: Contest-1709
// Rating/Difficulty: 900
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1709/submission/1709
// Solved on: 2026-12-14T18:25:57.680Z

n, q = map(int, input().split())
arr = list(map(int, input().split()))

prefix = [0]
for i in range(n-1):
    if arr[i+1] < arr[i]:
        prefix.append(prefix[-1] + arr[i] - arr[i+1])
    else:
        prefix.append(prefix[-1])

suffix = [0]
for i in range(n-1, 0, -1):
    if arr[i-1] < arr[i]:
        suffix.append(suffix[-1] + arr[i] - arr[i-1])
    else:
        suffix.append(suffix[-1])
suffix.reverse()

for _ in range(q):
    l, r = map(int, input().split())
    if r >= l:
        print(prefix[r-1] - prefix[l-1])
    else:
        print(suffix[r-1] - suffix[l-1])
