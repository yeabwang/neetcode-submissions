class Solution:
    def findMin(self, nums: List[int]) -> int:
        min_el = nums[0]

        for num in nums:
            min_el = min(min_el, num)
        
        return min_el