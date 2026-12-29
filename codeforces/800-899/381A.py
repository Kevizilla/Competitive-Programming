// Problem: A. Sereja and Dima
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/381/A
// Solved on: 2026-12-29T16:24:42.797Z

n = int(input())
a = list(map(int, input().split()))
l, r = 0, n - 1
s = [0, 0]
turn = 0
while l <= r:
    if a[l] > a[r]:
        s[turn] += a[l]
        l += 1
    else:
        s[turn] += a[r]
        r -= 1
    turn ^= 1
print(s[0], s[1])