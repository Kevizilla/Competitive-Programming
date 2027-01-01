// Problem: Subarray Sums Divisible by K
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/subarray-sums-divisible-by-k/
// Solved on: 2027-01-01T11:04:03.064Z

class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        mods = [i%k for i in nums]

        ans = 0
        fq = {0:1}

        prefix = 0
        for i in mods:
            prefix += i
            required = prefix % k
            ans += fq.get(required, 0)
            fq[required] = fq.get(required,0) + 1

        return ans