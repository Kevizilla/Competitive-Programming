// Problem: A. Line Trip
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1901/A
// Solved on: 2027-01-02T09:35:12.100Z

import sys

input = sys.stdin.readline


def solve():
    n, destination = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.insert(0, 0)
    ans = 0

    for i in range(n):
        diff = arr[i+1] - arr[i]
        ans = max(ans, diff)

    print(max(ans, 2 * (destination - arr[n])))



# t = 1
t = int(input())
for _ in range(t):
    solve()