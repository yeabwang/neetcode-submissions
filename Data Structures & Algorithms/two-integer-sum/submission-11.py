class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = dict()

        for i, n in enumerate(nums):
            if target - n not in res:
                res[n] = i
            else:
                return [res[target-n], i]