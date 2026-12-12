class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        vals = Counter(nums)
        return sorted(vals, reverse=True, key=vals.get)[:k]