// Problem: Lucky Numbers in a Matrix
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/lucky-numbers-in-a-matrix/
// Solved on: 2026-12-23T11:42:00.304Z

class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])

        row_min = [min(row) for row in matrix]

        col_max = [
            max(matrix[i][j] for i in range(m))
            for j in range(n)
        ]

        ans = []

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == row_min[i] and matrix[i][j] == col_max[j]:
                    ans.append(matrix[i][j])

        return ans