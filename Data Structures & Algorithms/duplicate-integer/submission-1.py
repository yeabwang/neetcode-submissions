class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        stored_values = {}

        for num in nums:
            stored_values[num] = stored_values.get(num, 0)+1
        
        for val in stored_values.values():
            if val != 1:
                return True
        
        return False
