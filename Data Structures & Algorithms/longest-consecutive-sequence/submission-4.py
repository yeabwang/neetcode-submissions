class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count = 0
        num_set = set(nums)
        
        for n in num_set:
            if n-1 not in num_set:
                count = 1
                i = n
                while i+1 in num_set:
                    count+=1
                    i+=1
                max_count = max(max_count, count)

        return max_count