// Problem: Subarray Sum Equals K
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/subarray-sum-equals-k/
// Solved on: 2026-12-27T08:49:54.572Z

class Solution:
    def subarraySum(self, arr: List[int], k: int) -> int:
        ans = 0

        fq = {0:1}
        cur = 0
        for i in arr:
            cur += i
            required = cur - k
            ans += fq.get(required, 0)
            fq[cur] = fq.get(cur, 0) + 1
        return ans