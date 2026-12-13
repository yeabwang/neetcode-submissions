class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # validate row
        for i in range(9):
            is_duplicate = set()
            for j in range(9):
                val = board[i][j]
                if val in is_duplicate:
                    return False
                elif val != ".":
                    is_duplicate.add(val)
        

        # validate col
        for i in range(9):
            is_duplicate = set()
            for j in range(9):
                val = board[j][i]
                if val in is_duplicate:
                    return False
                elif val != ".":
                    is_duplicate.add(val)

        # validate matr
        mat_start = [
            (0,0), (0,3), (0,6),
            (3,0), (3,3), (3,6),
            (6,0), (6,3), (6,6)
        ]

        for i, j in mat_start:
            is_duplicate = set()
            for row in range(i, i+3):
                for col in range(j, j+3):
                    val = board[row][col]

                    if val in is_duplicate:
                        return False
                    elif val != ".":
                        is_duplicate.add(val)
        
        return True













