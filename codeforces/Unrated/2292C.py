// Problem: C. Finding Shapes in the Clouds
// Platform: codeforces
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/contest/2292/problem/C
// Solved on: 2026-12-04T12:41:29.065Z

t = int(input())

for _ in range(t):
    n = int(input())
    s = input()
    z = s.count("0")
    o = n-z
    if n % 2 == 1:
        print("NO")
    else:
        cur = int(s[0])
        for i in s[1:]:
            cur ^= 1
            if cur != int(i):
                print("Yes")
                break
        else:
            print("No")