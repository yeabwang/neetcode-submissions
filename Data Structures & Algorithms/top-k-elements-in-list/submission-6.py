class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = {}

        for num in nums:
            counter[num] = counter.get(num, 0) + 1
        
        freq = [[] for _ in range(len(nums)+1)]

        for num, count in counter.items():
            freq[count].append(num)

        result = []
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                result.append(num)

                if len(result) == k:
                    return result