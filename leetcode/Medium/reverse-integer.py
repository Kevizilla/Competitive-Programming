// Problem: Reverse Integer
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/reverse-integer/
// Solved on: 2026-12-30T16:40:38.358Z

class Solution:
    def reverse(self, x: int) -> int:
        ans = ""
        if x < 0:
            ans += "-"

        s = str(x).strip("-")
        ans += s[::-1]

        if ans[0] == "-":
            if len(ans) > 11 or (len(ans) == 11 and ans > "-2147483648"):
                return 0
        else:
            if len(ans) > 10 or (len(ans) == 10 and ans > "2147483647"):
                return 0

        return int(ans)