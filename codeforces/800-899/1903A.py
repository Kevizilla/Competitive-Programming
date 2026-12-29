// Problem: A. Halloumi Boxes
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1903/A
// Solved on: 2026-12-29T16:28:40.361Z

for _ in range(int(input())):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    print("YES" if k > 1 or a == sorted(a) else "NO")