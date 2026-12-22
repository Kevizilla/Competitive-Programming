// Problem: A. Sum
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1742/A
// Solved on: 2026-12-22T18:01:28.844Z

for _ in range(int(input())):
    a, b, c = map(int, input().split())
    print("YES" if a + b == c or a + c == b or b + c == a else "NO")