// Problem: Count Primes
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/count-primes/
// Solved on: 2026-12-27T15:45:31.280Z

class Solution:
    def countPrimes(self, n: int) -> int:
        prime = set(range(2,n))

        for i in range(2, int(n**.5 + 1)):
            if i in prime:
                for j in range(i ** 2,n, i):
                    prime.discard(j)

        return len(prime)
