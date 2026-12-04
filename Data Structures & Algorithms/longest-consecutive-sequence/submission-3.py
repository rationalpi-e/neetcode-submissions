class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0

        for num in nums:
            if num - 1 not in nums:
                cur_num = num
                cur_long = 1
                while cur_num + 1 in nums:
                    cur_long += 1
                    cur_num += 1

                longest = max(longest , cur_long)

        return longest