// Problem: C - Love Song
// Platform: codeforces
// Contest: Contest-741245
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/741245/submission/402097417
// Solved on: 2026-12-14T11:21:50.717Z

n, q = map(int, input().split())
s = input()

prefix = [0]
for i in s:
    prefix.append(prefix[-1] + (ord(i) - 96))

for _ in range(q):
    l, r = map(int, input().split())
    print(prefix[r] - prefix[l - 1])
