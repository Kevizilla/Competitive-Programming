// Problem: Insert Interval
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/insert-interval/
// Solved on: 2026-12-22T17:55:32.876Z

class Solution:
    def insert(self, arr: list[list[int]], B: list[int]) -> list[list[int]]:
        n = len(arr)
        p1, p2 = 0, 0
        l_interval, r_interval = B

        found = False
        while p2 < n:
            if not found:
                if arr[p1][1] >= l_interval and arr[p1][0] <= r_interval:
                    found = True
                    starting = min(arr[p2][0], l_interval)
                    ending = max(r_interval, arr[p1][1])
                    p2 += 1
                else:
                    p1 += 1
                    p2 += 1
            else:
                if arr[p2][0] <= r_interval:
                    ending = max(arr[p2][1], r_interval)
                    p2 += 1
                else:
                    break
        if found:
            arr[p1:p2] = [[starting, ending]]
        else:
            arr.append([l_interval, r_interval])
            arr.sort(key = lambda x : x[0])
        return arr