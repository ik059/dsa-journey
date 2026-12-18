class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # LeetCode 217 - Contains Duplicate
        # Pattern: hash set
        # Time: O(n²), Space: O(1)
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] == nums[j]:
        #             return True
        # return False

        # LeetCode 217 - Contains Duplicate
        # Pattern: hash set
        # Time: O(n), Space: O(n)
        num_set = set()
        for i in range(len(nums)):
            if nums[i] in num_set:
                return True
            num_set.add(nums[i])
        return False

        