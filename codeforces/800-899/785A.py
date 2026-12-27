// Problem: A. Anton and Polyhedrons
// Platform: codeforces
// Contest: 800
// Rating/Difficulty: 800
// Language: Python3
// Verdict: Accepted
// URL: https://codeforces.com/problemset/problem/785/A
// Solved on: 2026-12-27T09:39:37.758Z

f = {"Tetrahedron": 4, "Cube": 6, "Octahedron": 8, "Dodecahedron": 12, "Icosahedron": 20}
n = int(input())
print(sum(f[input().strip()] for _ in range(n)))