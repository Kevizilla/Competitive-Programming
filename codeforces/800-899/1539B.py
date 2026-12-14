// Problem: 1539B - Love Song
// Platform: codeforces
// Contest: Contest-1539
// Rating/Difficulty: 800
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1539/submission/1539
// Solved on: 2026-12-14T11:20:25.992Z

n, q = map(int, input().split())
s = input()

prefix = [0]
for i in s:
    prefix.append(prefix[-1] + (ord(i) - 96))

for _ in range(q):
    l, r = map(int, input().split())
    print(prefix[r] - prefix[l - 1])
