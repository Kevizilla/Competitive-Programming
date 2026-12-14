// Problem: 1788A - One and Two
// Platform: codeforces
// Contest: Contest-1788
// Rating/Difficulty: 800
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/1788/submission/1788
// Solved on: 2026-12-14T12:33:27.900Z

t = int(input())

for t in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    twos = arr.count(2)
    if twos % 2 == 1:
        print(-1)
    else:
        cur = 0
        for i in range(n):
            if arr[i] == 2:
                cur += 1
            if cur == twos//2:
                print(i+1)
                break

