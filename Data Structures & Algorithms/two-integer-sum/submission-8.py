class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        all_sums = {}

        for i, num in enumerate(nums):
            val = target - num

            if num not in all_sums and val not in all_sums:
                all_sums[val]  = i
            
            else:
                return sorted([i, all_sums[num]])