class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_counter = {}

        for num in nums:
            num_counter[num] = num_counter.get(num, 0) + 1

        sorted_counter = dict(sorted(num_counter.items(), key= lambda item: item[1], reverse=True))

        return list(sorted_counter.keys())[:k]
        

        # Time complexity: O(n log n)
        # space complexity: O(n)


