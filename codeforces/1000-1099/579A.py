// Problem: A. Raising Bacteria
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/579/A
// Solved on: 2027-01-02T07:33:54.551Z

import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    ans = 1
    while n > 1:
        ans += n % 2
        n //= 2
    print(ans)


t = 1
# t = int(input())
for _ in range(t):
    solve()