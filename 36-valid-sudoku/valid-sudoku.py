class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        for i, row in enumerate(board):
            for j, n in enumerate(row):
                if n != ".":
                    for key in ((i,n), (n,j), (i//3,j//3,n)):
                        if key in seen:
                            return False
                        seen.add(key)
        return True