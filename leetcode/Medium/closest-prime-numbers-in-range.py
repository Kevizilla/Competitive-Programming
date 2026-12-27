// Problem: Closest Prime Numbers in Range
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/closest-prime-numbers-in-range/
// Solved on: 2026-12-27T17:30:52.689Z


class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        primes = [True] * (right + 1)
        primes[0] = primes[1] = False

        for i in range(2, isqrt(right) + 1):
            if primes[i]:
                for j in range(i * i, right + 1, i):
                    primes[j] = False

        prev = -1
        ans = [-1, -1]
        minimum = float('inf')

        for i in range(left, right + 1):
            if primes[i]:
                if prev != -1:
                    diff = i - prev

                    if diff < minimum:
                        minimum = diff
                        ans = [prev, i]

                    if minimum == 1:
                        return ans

                prev = i

        return ans