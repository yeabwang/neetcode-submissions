class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        deducted = dict()

        for i in range(len(nums)):
            if target - nums[i] not in deducted:
                deducted[nums[i]] = i
            else:
                return [deducted[target - nums[i]], i]