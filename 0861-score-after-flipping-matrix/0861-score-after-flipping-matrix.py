class Solution:
    def matrixScore(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        total = 0

        for j in range(n):
            ones = 0

            for i in range(m):
                if grid[i][0] == 0:
                    value = 1 - grid[i][j]
                else:
                    value = grid[i][j]

                if value == 1:
                    ones += 1

            ones = max(ones, m - ones)

            total += ones * (2 ** (n - j - 1))

        return total