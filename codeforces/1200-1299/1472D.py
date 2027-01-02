// Problem: D. Even-Odd Game
// Platform: codeforces
// Contest: 1200
// Rating/Difficulty: 1200
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1472/D
// Solved on: 2027-01-02T07:36:08.809Z

import sys

input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    arr.sort(reverse = True)
    a = 0
    b = 0
    start = 1

    for i in arr:
        if start:
            if i % 2 == 0:
                a += i
        else:
            if i % 2 == 1:
                b += i

        start ^= 1

    if a > b:
        print("Alice")
    elif a < b:
        print("Bob")
    else:
        print("Tie")


# t = 1
t = int(input())
for _ in range(t):
    solve()