// Problem: C. Count ABC
// Platform: codeforces
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/gym/739483/problem/C
// Solved on: 2026-12-09T11:19:04.995Z

n = int(input())
s = input()
a = [0]
b = []
c = [0]
ans = 0

for i in range(n):
    if s[i] == 'B':
        b.append(i)

    if s[i] == 'A':
        a.append(a[-1] + 1)
    else:
        a.append(a[-1])
    if s[i] == 'C':
        c.append(c[-1] + 1)
    else:
        c.append(c[-1])

for i in b:
    a_count = a[i + 1]
    c_count = c[-1] - c[i]
    ans += a_count * c_count

print(ans)