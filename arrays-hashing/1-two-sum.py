class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # O(n^2)    
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]

        #O(n)
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in nums and nums.index(needed) != i:
                return [i,nums.index(needed)]

        