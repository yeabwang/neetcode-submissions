class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:    
        sorted_nums = self.merge_sort(nums)

        i = 0
        while i+1 < len(sorted_nums):
            if sorted_nums[i+1] == sorted_nums[i]:
                return True
            i+=1
        else:
            return False
    
    def merge_sort(self,nums):
        if len(nums) <=1:
            return nums
        
        mid = len(nums)//2
        left = self.merge_sort(nums[:mid])
        right = self.merge_sort(nums[mid:])

        return self.merge(left,right)
    
    def merge(self,left,right):

        i = j = 0
        merged = []

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i+=1
            else:
                merged.append(right[j])
                j+=1
        
        merged.extend(left[i:])
        merged.extend(right[j:])

        return merged
            
        # Time complexity: O(n log n)
        # Space complexity: O(1)

        
    