// Problem: B. Grapefruit Juice
// Platform: codeforces
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/contest/2292/problem/B
// Solved on: 2026-12-04T12:40:59.243Z

t = int(input())

for _ in range(t):
    n, needed, points = map(int, input().split())
    arr = list(map(int, input().split()))
    ans = 0
    arr.sort(reverse=True)
    breaking_point = -1
    x = []
    for i in range(n):
        if arr[i] > points:
            ans += arr[i]
        else:
            breaking_point = i
            break

    if breaking_point != -1:
        arr = arr[breaking_point:]
        prefix = [0]
        arr.sort()
        for i in arr:
            prefix.append(i+ prefix[-1])

        l = 0
        r = needed
        while r <= len(arr):
            cur_sum = prefix[r] - prefix[l]
            if cur_sum > points:
                ans += cur_sum
            else:
                ans += points
            l += needed
            r += needed

        if l != n-breaking_point:
            ans += sum(arr[l:])

    print(ans)