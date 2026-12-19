class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        from collections import defaultdict
        res = defaultdict()
        for i, n in enumerate(nums):
            val = target - n
            if val not in res:
                res[n] = i
            else:
                return [res[val], i]