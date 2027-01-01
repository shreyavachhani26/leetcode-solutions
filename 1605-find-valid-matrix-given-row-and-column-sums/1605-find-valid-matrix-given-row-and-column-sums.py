class Solution:
    def restoreMatrix(self, rowSum: list[int], colSum: list[int]) -> list[list[int]]:
        m = len(rowSum)
        n = len(colSum)

        matrix = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                value = min(rowSum[i], colSum[j])

                matrix[i][j] = value

                rowSum[i] -= value
                colSum[j] -= value

        return matrix