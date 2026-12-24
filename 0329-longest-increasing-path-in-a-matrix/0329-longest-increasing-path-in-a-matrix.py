class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:

        def dfs(i: int, j: int):

            if dp[i][j] != -1:
                return dp[i][j]

            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

            dp[i][j] = 1

            for di, dj in directions:

                ni, nj = i + di, j + dj

                if (0 <= ni < n and 0 <= nj < m and
                    matrix[ni][nj] > matrix[i][j]):

                    dp[i][j] = max(dp[i][j], 1 + dfs(ni, nj))

            return dp[i][j]

        n, m = len(matrix), len(matrix[0])
        dp = [[-1] * m for _ in range(n)]

        max_path = 0

        for i in range(n):
            for j in range(m):

                if dp[i][j] != -1:
                    continue
                else:
                    dfs(i, j)

                if dp[i][j] > max_path:
                    max_path = dp[i][j]

        return max_path