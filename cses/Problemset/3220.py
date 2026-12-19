// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19649623/
// Solved on: 2026-12-19T17:07:55.809Z

from itertools import accumulate

def generate(n, x, a, b, c):
    arr = []
    for _ in range(n):
        arr.append(x)
        x = (a * x + b) % c
    return arr

n, k = map(int, input().split())
x, a, b, c = map(int, input().split())
arr = generate(n, x, a, b, c)
ans = 0

prefix = list(accumulate(arr, initial=0))

l, r = 1, k
while r <= n:
    ans ^= prefix[r] - prefix[l-1]
    l += 1
    r += 1

print(ans)
