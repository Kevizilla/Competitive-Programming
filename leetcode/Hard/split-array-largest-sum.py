// Problem: Split Array Largest Sum
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/split-array-largest-sum/
// Solved on: 2026-12-09T19:21:25.110Z

def isValid(arr, maximum, groups):
    g = 1
    cur = 0
    max_val = 0
    for i in arr:
        if cur + i > maximum:
            cur = i
            g += 1
            if g > groups:
                return False, maximum
        else:
            cur += i
        max_val = max(max_val, cur)
    return True, max_val

class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        l = max(nums)
        r = sum(nums)
        while l < r:
            mid = (l + r) // 2
            valid, x = isValid(nums, mid, k)
            if valid:
                r = x
            else:
                l = mid + 1
        return l
