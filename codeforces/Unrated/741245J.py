// Problem: J - Ilya and Queries
// Platform: codeforces
// Contest: Contest-741245
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/741245/submission/402200604
// Solved on: 2026-12-14T19:32:19.194Z

s = input()
q = int(input())
n = len(s)

prefix = [0]
for i in range(n-1):
    if s[i] == s[i+1]:
        prefix.append(prefix[-1] + 1)
    else:
        prefix.append(prefix[-1])

for _ in range(q):
    l, r = map(int, input().split())
    print(prefix[r-1] - prefix[l-1])


