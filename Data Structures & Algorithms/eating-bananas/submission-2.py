class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left , right = 1, max(piles)
        time = right
 
        while left <= right:
            mid = (left + right)// 2
            hours = 0
            for p in piles:
                hours += math.ceil(p/mid)

            if hours <= h:
                time = min(mid, time)
                right = mid - 1
            else:
                left = mid + 1

        return  time