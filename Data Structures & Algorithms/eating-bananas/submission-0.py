import math

class Solution:
    def cal_hour(self, k, piles):
        tot_hr = 0
        for ban in piles:
            tot_hr += math.ceil(ban/k)
        return tot_hr

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        k = 0

        while left <= right:
            mid = (left+right)//2
            hour = self.cal_hour(mid, piles)

            if hour <= h:
                k = mid
                right = mid-1
            else:
                left = mid+1
        return k