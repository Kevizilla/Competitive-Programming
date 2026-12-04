// Problem: A. Picnic for Two
// Platform: codeforces
// Contest: 1400
// Rating/Difficulty: 1400
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/contest/2292/problem/A
// Solved on: 2026-12-04T12:40:35.045Z

t = int(input())

for _ in range(t):
    l, a, b = map(int, input().split())
    a_s = set()
    b_s = set()
    for i in range(0, 10**5, a):
        cur = i % l
        if cur in a_s:
            break
        else:
            a_s.add(cur)
    for i in range(0, 10**5, b):
        cur = i % l
        if cur in b_s:
            break
        else:
            b_s.add(cur)
    print(len(a_s & b_s))