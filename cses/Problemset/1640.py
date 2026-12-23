// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19197397/
// Solved on: 2026-12-23T07:37:23.352Z

n, target = map(int, input().split())
arr = list(map(int, input().split()))
 
arr = [(arr[i], i) for i in range(n)]
arr.sort()
 
left, right = 0, n - 1
 
while left < right:
    total = arr[left][0] + arr[right][0]
 
    if total == target:
        print(arr[left][1] + 1, arr[right][1] + 1)
        break
    elif total < target:
        left += 1
    else:
        right -= 1
else:
    print("IMPOSSIBLE")
