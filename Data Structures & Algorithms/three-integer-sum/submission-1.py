class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        mylist = []

        for  i in range(len(nums)-1):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left = i + 1
            right = len(nums) -1 
            while left < right:
                ans = nums[i] + nums[left] + nums[right]
                if ans == 0:
                    mylist.append([nums[i],nums[left], nums[right]])
                    right -= 1
                    left += 1
                    while nums[left] == nums[left-1]:
                        left += 1
                    while nums[right] == nums[right-1]:
                        right -= 1
                elif ans > 0:
                    right -= 1
                else: 
                    left += 1

        return mylist