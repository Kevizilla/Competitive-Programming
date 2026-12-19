// Problem: Painter's Partition Problem
// Platform: geeksforgeeks
// Language: unknown
// Verdict: Accepted
// URL: https://www.geeksforgeeks.org/problems/the-painters-partition-problem1535/1
// Solved on: 2026-12-19T07:37:54.117Z

def isValid(arr, check, total_painters):
    painter = 1
    cur = 0
    for i in arr:
        if cur + i <= check:
            cur += i
        else:
            painter += 1
            cur = i
            if painter > total_painters:
                return False
    return True

class Solution:
    def minTime(self, arr, k):
        # code here
        l = max(arr)
        r = sum(arr)
        ans = float('inf')

        while l < r:
            mid = (l + r)//2
            if isValid(arr, mid, k):
                r = mid
                ans = min(ans, mid)
            else:
                l = mid + 1
        return l
