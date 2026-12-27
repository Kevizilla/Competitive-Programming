// Problem: Smallest Value After Replacing With Sum of Prime Factors
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/smallest-value-after-replacing-with-sum-of-prime-factors/
// Solved on: 2026-12-27T18:17:32.356Z

class Solution:
    def smallestValue(self, n: int) -> int:
        spf_arr = list(range(n+1))

        for i in range(2, int(n**0.5)+1):
            if spf_arr[i] == i:
                for j in range(i ** 2, n+1, i):
                    if spf_arr[j] == j:
                        spf_arr[j] = i

        while spf_arr[n] != n:
            new_val = 0
            temp = n
            while n > 1:
                power = 0
                spf = spf_arr[n]

                while n % spf == 0:
                    power += 1
                    n //= spf

                new_val += spf * power
                if temp == new_val:
                    return temp
            n = new_val

        return n


