// Problem: ZC - Pasha and String
// Platform: codeforces
// Contest: Contest-741245
// Language: PyPy 3-64
// Verdict: Accepted
// URL: https://codeforces.com/contest/741245/submission/402474431
// Solved on: 2026-12-16T18:44:47.946Z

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
