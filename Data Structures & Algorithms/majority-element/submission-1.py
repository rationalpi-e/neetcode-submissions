class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        num_dict = defaultdict(int)

        for num in nums:
            num_dict[num] += 1

        return sorted(num_dict, key = lambda x : num_dict[x], reverse = True)[0]