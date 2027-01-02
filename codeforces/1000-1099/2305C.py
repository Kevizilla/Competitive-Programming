// Problem: C. Who Clapped?
// Platform: codeforces
// Contest: 1000
// Rating/Difficulty: 1000
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/2305/C
// Solved on: 2027-01-02T09:29:16.034Z

import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    mini = min(arr)
    ans = 0

    for i in range(n-1):
        if abs(arr[i] - arr[i+1]) > 1:
            print(-1)
            return


    for i in range(n):
        l_tag = False
        r_tag = False
        if i == 0 or arr[i] <= arr[i-1]:
            l_tag = True
        if i == n-1 or arr[i] <= arr[i+1]:
            r_tag = True
        if l_tag and r_tag:
            ans += 1

    print(ans)


# t = 1
t = int(input())
for _ in range(t):
    solve()