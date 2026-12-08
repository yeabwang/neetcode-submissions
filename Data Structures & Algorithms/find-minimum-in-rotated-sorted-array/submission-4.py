class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        min_el = nums[0]

        while left <= right:
            if nums[left] < nums[right]:
                min_el = min(min_el, nums[left])
                return min_el
            
            mid = (left+right)//2
            min_el = min(nums[mid], min_el)

            if nums[left] <= nums[mid]:
                left+=1
            else:
                right-=1
        
        return min_el
