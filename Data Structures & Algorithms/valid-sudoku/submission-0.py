class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        i = j = 0
        # check rows
        for i in range(9):
            is_duplicate = set()
            for j in range(9):
                item = board[i][j]
                if item in is_duplicate:
                    return False
                elif item != ".":
                    is_duplicate.add(item)
                
        
        # check col
        for i in range(9):
            is_duplicate = set()
            for j in range(9):
                item = board[j][i]
                if item in is_duplicate:
                    return False
                elif item != ".":
                    is_duplicate.add(item)
        
        start_pos = [
            (0,0), (0,3), (0,6),
            (3,0), (3,3), (3,6),
            (6,0), (6,3), (6,6)
        ]

        for i, j in start_pos:
            is_duplicate = set()
            for row in range(i, i+3):
                for col in range(j, j+3):
                    item = board[row][col]
                    if item in is_duplicate:
                        return False
                    elif item != ".":
                        is_duplicate.add(item) 
        return True















