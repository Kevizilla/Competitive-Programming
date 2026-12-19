// Problem: B. WOW Factor
// Platform: codeforces
// Contest: 1300
// Rating/Difficulty: 1300
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1178/B
// Solved on: 2026-12-19T16:59:04.485Z

s = input()
ans = 0

total = 0
cont = 0
x = 0
prefix = []
for i in s:
    if cont == 0:
        if i == 'v':
            cont += 1
    else:
        if i == 'v':
            cont += 1
            total += cont-1 - x
            x += 1
        else:
            cont = 0
            x = 0
    prefix.append(total)


for i in range(len(s)-2):
    if s[i] == "o":
        cur = prefix[i]
        ans += cur * (total - cur)

print(ans)