// Problem: Maximum Sum Obtained of Any Permutation
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/maximum-sum-obtained-of-any-permutation/
// Solved on: 2026-12-26T14:59:41.086Z

class Solution:
    def maxSumRangeQuery(self, nums, requests):
        MOD = 10**9 + 7
        n = len(nums)

        diff = [0] * (n + 1)

        for l, r in requests:
            diff[l] += 1
            diff[r + 1] -= 1

        for i in range(1, n):
            diff[i] += diff[i - 1]

        nums.sort()
        diff[:n] = sorted(diff[:n])

        ans = 0

        for i in range(n):
            ans += nums[i] * diff[i]

        return ans % MOD