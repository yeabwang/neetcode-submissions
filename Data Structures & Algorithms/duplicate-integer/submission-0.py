class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checker = set(nums)

        if len(checker) == len(nums):
            return False
        else:
            return True