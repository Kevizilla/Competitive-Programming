// Problem: Task
// Platform: cses
// Language: unknown
// Verdict: ACCEPTED
// URL: https://cses.fi/problemset/result/19750378/
// Solved on: 2027-01-01T10:30:50.890Z

import sysinput = sys.stdin.readline def solve():    n, target = map(int, input().split())    arr = list(map(int, input().split()))     freq = {0: 1}    prefix = 0    ans = 0     for x in arr:        prefix += x        ans += freq.get(prefix - target, 0)        freq[prefix] = freq.get(prefix, 0) + 1     print(ans) solve()