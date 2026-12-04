// Problem: C. Stripes
// Platform: codeforces
// Contest: 900
// Rating/Difficulty: 900
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/1742/C
// Solved on: 2026-12-04T13:42:43.184Z

t = int(input())

for _ in range(t):
    board = []
    if _ == t-1:
        y = 7
    else:
        y = 8
    for _ in range(y):
        x = input()
        while x == "":
            x = input()
        board.append(x)
    #rows
    found = False
    for i in board:
        cur = set(i)
        if len(cur) == 1 and "R" in cur:
            found = True
            print("R")
            break
    if not found:
        print("B")
