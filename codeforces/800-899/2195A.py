// Problem: A. Sieve of Erato67henes
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/2195/A
// Solved on: 2026-12-25T10:41:20.975Z

t = int(input())

for _ in range(t):
    n = int(input())
    arr = set(map(int, input().split()))
    if 1 in arr and 67 in arr:
        print("Yes")
    else:
        print("No")
