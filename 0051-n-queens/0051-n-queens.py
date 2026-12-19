class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        if n < 4:
            return [["Q"]] if n == 1 else []

        result = []
        board = ["." * n for _ in range(n)]
        def isSafe(row, col):
            for r in range(row):
                for c in range(n):
                    if board[r][c] == "Q":
                        if c == col:
                            return False
                        if abs(r - row) == abs(c - col):
                            return False
            return True

        def findSol(row):
            if row == n:
                result.append(board[:])
                return

            for col in range(n):
                if isSafe(row, col):
                    board[row] = board[row][:col] + "Q" + board[row][col+1:]
                    findSol(row + 1)
                    board[row] = "." * n

        findSol(0)
        return result