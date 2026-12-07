// Problem: A. Generous Kefa
// Platform: codeforces
// Contest: 900
// Rating/Difficulty: 900
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/841/A
// Solved on: 2026-12-07T19:33:30.121Z

from collections import Counter

n, k = map(int, input().split())
arr = input()
fq = Counter(arr)

x = 0
while len(fq) > 0 and x < k:
    for i in fq.copy():
        fq[i] -= 1
        if fq[i] == 0:
            del fq[i]
    x += 1

if len(fq) == 0:
    print('YES')
else:
    print('NO')

