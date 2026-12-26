class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        n, m = len(matrix), len(matrix[0])

        zeros = []

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    zeros.append([i, j])

        for i, j in zeros:
            for k in range(n):
                matrix[k][j] = 0

            for k in range(m):
                matrix[i][k] = 0