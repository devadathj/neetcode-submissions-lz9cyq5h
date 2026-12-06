class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:

        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])

        if obstacleGrid[ROWS - 1][COLS - 1] == 1:
            return 0

        path_check = {}

        def path(i, j):
            if i >= ROWS or j >= COLS:
                return 0

            if i == ROWS - 1 and j == COLS - 1:
                return 1

            if (i, j) in path_check:
                return path_check[(i, j)]

            if obstacleGrid[i][j] == 1:
                return 0

            path_check[(i, j)] = path(i + 1, j) + path(i, j + 1)

            return path_check[(i, j)]

        return path(0, 0)

            