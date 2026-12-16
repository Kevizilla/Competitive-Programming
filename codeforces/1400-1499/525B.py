// Problem: 525B - Pasha and String
// Platform: codeforces
// Contest: Contest-525
// Rating/Difficulty: 1400
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/525/submission/525
// Solved on: 2026-12-16T14:12:36.821Z

from itertools import accumulate

s = input()
q = int(input())
n = len(s)
queries = list(map(int, input().split()))
diff_arr = [0]*n

for i in queries:
    diff_arr[i-1] += 1
    if i != 1:
        diff_arr[n-i+1] -= 1

diff_arr = list(accumulate(diff_arr))
ans = []

for i in range(n):
    if diff_arr[i] % 2 == 1:
        ans.append(s[n-1-i])
    else:
        ans.append(s[i])

print("".join(ans))
