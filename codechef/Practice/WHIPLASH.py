// Problem: WHIPLASH
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/START269D/problems/WHIPLASH
// Solved on: 2026-12-16T15:36:18.691Z

from enum import Flag

t = int(input())


for _ in range(t):
    n, s = map(int, input().split())
    time = list(map(int, input().split()))
    target = list(map(int, input().split()))
    ans = 0
    work_done = 0
    time_worked = 0
    not_possible = False

    for tm, r in zip(time, target):
        r = r - work_done
        tm = tm - time_worked
        while r > tm and tm > 0:
            r -= 3
            ans += 5
            work_done += 3
            tm -= 1
            time_worked += 1
        if not (tm == 0 and r > 0):
            ans += tm
            work_done += tm
            time_worked += tm
        else:
            not_possible = True
            print(-1)
            break
    if not not_possible:
        ans += s - time[-1]
        print(ans)
