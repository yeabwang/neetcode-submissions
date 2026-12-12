class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        val = Counter(nums)
        return sorted(val, key=val.get, reverse=True)[:k]           