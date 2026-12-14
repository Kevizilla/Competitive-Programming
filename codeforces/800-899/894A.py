// Problem: 894A - QAQ
// Platform: codeforces
// Contest: Contest-894
// Rating/Difficulty: 800
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/894/submission/894
// Solved on: 2026-12-14T12:51:50.408Z

s = input()
ans = 0

prefix = [0]
for i in s:
    if i == "Q":
        prefix.append(prefix[-1] + 1)
    else:
        prefix.append(prefix[-1])

suffix = [0]
for i in s[::-1]:
    if i == "Q":
        suffix.append(suffix[-1] + 1)
    else:
        suffix.append(suffix[-1])
suffix.reverse()

for i in range(len(s)):
    if s[i] == "A":
        ans += prefix[i] * suffix[i]

print(ans)

