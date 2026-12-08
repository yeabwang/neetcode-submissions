class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tracker = {
            # num : ind
            # {4:0, } [1, ]
        }
        act = []

        for i, num in enumerate(nums):
            val = target - num
            if num not in tracker:
                tracker[val] = i
            else:
                act.extend([tracker[num], i])
        return act