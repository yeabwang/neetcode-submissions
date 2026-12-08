class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        results = {}

        for i, num in enumerate(nums):
            val = target - num
            if val not in results and num not in results:
                results[val] = i
            else:
                return sorted([i,results[num]])