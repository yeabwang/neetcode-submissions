class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicates = {}

        for num in nums:
            duplicates[num] = duplicates.get(num, 0)  +1
        
        for num, count in duplicates.items():
            if count > 1:
                return True
        else:
            return False
        
        # Time complexity: O(n)
        # space complexity: O(n)