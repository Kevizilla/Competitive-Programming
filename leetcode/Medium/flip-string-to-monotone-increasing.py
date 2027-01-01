// Problem: Flip String to Monotone Increasing
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/flip-string-to-monotone-increasing/
// Solved on: 2027-01-01T07:42:25.937Z

from itertools import accumulate


def parse(x:str) -> float:
    c = int(x[x.index("/")+1:])
    a = int(x[:x.index("+")])
    b = int(x[x.index("+")+1:x.index(")")])
    return (a+ b)/c


class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        arr = list(s)
        n = len(arr)
        ans = 0

        prefix = list(accumulate(
            arr,
            lambda a, b: a + 1 if b == "0" else a - 1,
            initial=0
        ))

        split_point = prefix.index(max(prefix))
        ans += split_point - arr[:split_point].count("0")
        ans += n - split_point - arr[split_point:].count("1")
        return ans