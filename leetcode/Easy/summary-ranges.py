// Problem: Summary Ranges
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/summary-ranges/
// Solved on: 2026-12-18T09:27:48.017Z

class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ans = []
        if not nums:
            return ans
        l = nums[0]
        r = l
        tag = False

        for i in range(len(nums)):
            tag = False
            if nums[i] == r:
                r += 1
            else:
                if r-l < 2:
                    ans.append(str(l))
                else:
                    ans.append(f'{l}->{r-1}')
                l = nums[i]
                r = l+1
                tag = True
        if not tag or l not in ans:
            if r - l < 2:
                ans.append(str(l))
            else:
                ans.append(f'{l}->{r - 1}')

        return ans

