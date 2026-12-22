// Problem: A. Sum of Round Numbers
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1352/A
// Solved on: 2026-12-22T18:14:05.115Z

for _ in range(int(input())):
    s = input().strip()
    res = []
    for i, ch in enumerate(s):
        if ch != "0":
            res.append(ch + "0" * (len(s) - 1 - i))
    print(len(res))
    print(*res)