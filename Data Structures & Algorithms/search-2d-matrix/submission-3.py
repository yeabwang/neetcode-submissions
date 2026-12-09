class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            if row[0] <= target and row[-1] >= target:
                i, j = 0, len(row)

                while i <= j:
                    mid = (i+j)//2

                    if target == row[mid]:
                        return True
                    elif target > row[mid]:
                        i+=1
                    else:
                        j-=1
                else:
                    return False
        else:
            return False
                
