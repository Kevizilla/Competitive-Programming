// Problem: Q - Good Digit Strings
// Platform: codeforces
// Contest: Contest-743879
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/743879/submission/403699497
// Solved on: 2026-12-26T14:31:58.245Z

import sys

input = sys.stdin.readline

MOD = 10**9 + 7
def solve():
    n = int(input())
    possible_odd = (n+1)//2
    possible_even = n//2
    print((pow(5, possible_odd, MOD) * pow(4, possible_even, MOD)) % MOD)


# t = 1
t = int(input())
for _ in range(t):
    solve()