// Problem: Closest Prime Numbers in Range
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/closest-prime-numbers-in-range/
// Solved on: 2026-12-27T17:29:06.889Z

from math import isqrt

class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        primes = [False, False] + [True] * (right - 1)

        for i in range(2, isqrt(right) + 1):
            if primes[i]:
                for j in range(i**2, right + 1, i):
                    primes[j] = False

        primes_in_range = []

        for k in range(left, right + 1):
            if primes[k]:
                primes_in_range.append(k)

        if len(primes_in_range) < 2:
            return [-1, -1]

        ans = [primes_in_range[0], primes_in_range[1]]
        minimum = ans[1] - ans[0]

        for i in range(1, len(primes_in_range) - 1):
            cur = [primes_in_range[i], primes_in_range[i + 1]]
            diff = cur[1] - cur[0]

            if diff < minimum:
                ans = cur.copy()
                minimum = diff

        return ans