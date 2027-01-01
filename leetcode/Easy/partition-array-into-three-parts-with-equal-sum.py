// Problem: Partition Array Into Three Parts With Equal Sum
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/partition-array-into-three-parts-with-equal-sum/?utm_source=chatgpt.com
// Solved on: 2027-01-01T08:16:48.445Z

class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        s = sum(arr)
        if s % 3 != 0:
            return False

        part = s//3
        c = 0
        temp = 0
        for i in arr:
            temp += i
            if temp == part:
                c += 1
                temp = 0

        if c >= 3:
            return True
        return False