// Problem: WHIPLASH
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/START269D/problems/WHIPLASH?tab=statement
// Solved on: 2026-12-27T15:16:48.719Z

t = int(input())

for _ in range(t):
    n, s = map(int, input().split())
    time = list(map(int, input().split()))
    target = list(map(int, input().split()))
    ans = 0
    work_done = 0
    time_worked = 0
    possible = True

    for tm, wk in zip(time, target):
        tm -= time_worked
        wk -= work_done
        time_worked += tm

        while wk > tm and tm > 0:
            wk -= 3
            tm -= 1
            ans += 5
            work_done += 3
        if not(tm == 0 and wk > 0):
            ans += tm
            work_done += tm
        else:
            possible = False
            print(-1)
            break
    if possible:
        ans += s-time[-1]
        print(ans)
