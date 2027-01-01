// Problem: C. Number of Ways
// Platform: codeforces
// Contest: 1700
// Rating/Difficulty: 1700
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/466/C
// Solved on: 2027-01-01T10:12:07.035Z

n = int(input())
arr = list(map(int, input().split()))

total = sum(arr)

if total % 3 != 0:
    print(0)
else:
    target = total // 3

    prefix = 0
    count = 0
    ans = 0

    for x in arr[:-1]:
        prefix += x

        if prefix == 2 * target:
            ans += count

        if prefix == target:
            count += 1

    print(ans)