class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count= {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        for k, v in count.items():
            if v > 1:
                return True
        else:
            return False

