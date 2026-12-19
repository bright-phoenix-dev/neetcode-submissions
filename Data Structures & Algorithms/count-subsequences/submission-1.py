class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        memo = [[-1] * (n + 1) for _ in range(m + 1)]
        def f(i, j):
            if j == n:
                return 1
            if i == m:
                return 0
            if memo[i][j] != -1:
                return memo[i][j]
            if s[i] == t[j]:
                memo[i][j] = f(i + 1, j + 1) + f(i + 1, j)
                return memo[i][j]
            else:
                memo[i][j] = f(i + 1, j)
                return memo[i][j]
        return f(0, 0)