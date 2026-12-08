class Solution:
    def is_exits(self, row, target):
        left, right = 0, len(row)-1

        while left <= right:
            mid = (left+right)//2

            if row[mid] == target:
                return True
            elif row[mid] < target:
                left+=1
            else:
                right-=1
        else:
            return False

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            if self.is_exits(row,target):
                return True
        else:
            return False
    
    # Time complexity: O(m * log n)
    # Space complexity: O(1)
