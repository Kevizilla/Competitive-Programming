// Problem: Length of Last Word
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/length-of-last-word/
// Solved on: 2026-12-30T16:47:19.835Z

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.strip()
        x = s[::-1].find(" ")
        if x == -1:
            return len(s)
        return x