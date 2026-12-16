// Problem: FIVESETS
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/START269D/problems/FIVESETS
// Solved on: 2026-12-16T15:48:36.585Z

# cook your dish here
n, s = map(int, input().split())

x = 4 * n
if s <= x:
    print(0)
else:
    print(s-x)
