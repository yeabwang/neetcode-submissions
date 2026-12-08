class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        results = [1] * len(nums)

        for i in range(1, len(nums)):
            results[i] = results[i-1] * nums[i-1]
        
        suffix = 1

        for i in range(len(nums)-1, -1, -1):
            results[i] *= suffix
            suffix *= nums[i]
        
        return results