class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()

        for i in range(9):
            for j in range(9):
                num = board[i][j]

                if num == ".":
                    continue

                row = ("r", i, num)
                col = ("c", j, num)
                box = ("b", i//3, j//3, num)

                if row in seen or col in seen or box in seen:
                    return False

                seen.update([row, col, box])

        return True