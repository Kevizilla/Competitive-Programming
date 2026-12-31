// Problem: Valid Palindrome
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/valid-palindrome/
// Solved on: 2026-12-31T10:28:47.236Z

class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            if s[l].isalnum():
                if s[r].isalnum():
                    if s[l].lower() == s[r].lower():
                        l += 1
                        r -= 1
                    else:
                        return False
                else:
                    r -= 1
            else:
                l += 1
        return True