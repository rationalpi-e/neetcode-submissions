class Solution:
    def trap(self, height: List[int]) -> int:
        left,right = 0 ,  len(height) - 1
        max_water = 0
        max_left, max_right = 0 , 0

        while left < right:
            if height[left] < height[right]:
                max_left = max(max_left , height[left]) 
                max_water += max_left - height[left]
                left += 1

            else:
                max_right = max(max_right, height[right])
                max_water += max_right - height[right]
                right -= 1

        return max_water