// Problem: Lucky Numbers in a Matrix
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/lucky-numbers-in-a-matrix/
// Solved on: 2026-12-23T11:31:32.330Z

class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        n = len(matrix)

        for i, col in enumerate(zip(*matrix)):
            y = max(col)
            for i in matrix:
                if min(i) == y:
                    ans.append(y)
        return ans