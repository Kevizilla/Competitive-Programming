// Problem: E. Everyone But Me
// Platform: codeforces
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/gym/739483/problem/E
// Solved on: 2026-12-09T11:35:55.917Z

from math import gcd

n = int(input())
arr = list(map(int, input().split()))

prefix = [arr[0]]
suffix = [arr[-1]]

cur = arr[0]
for i in arr[1:]:
    cur = gcd(cur, i)
    prefix.append(cur)

cur = arr[-1]
for i in arr[n-2::-1]:
    cur = gcd(cur, i)
    suffix.append(cur)

for i in range(n):
    if i == 0:
        print(suffix[n-2], end=" ")
    elif i == n-1:
        print(prefix[n-2])
    else:
        print(gcd(prefix[i-1], suffix[n- 2 - i]), end=" ")
