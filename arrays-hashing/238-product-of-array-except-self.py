from unittest import result


class Solution:
    # O(n²)
    # def productExceptSelf(self, nums: list[int]) -> list[int]:
    #     product = []
    #     for i in range(len(nums)):
    #         prod = 1
    #         for j in range(len(nums)):
    #             if j != i:
    #                 prod = prod  * nums[j]
    #                 print(prod)
    #         product.append(prod)
    #     return product
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left = 1
        right = 1
        results = [1] * len(nums)
        for i in range(len(nums)):
            results[i] = left            
            left = left * nums[i]
        for i in range(len(nums) - 1, -1, -1):
            results[i] = results[i] * right
            right = right * nums[i]
        return results

Solution().productExceptSelf([1,2,3,4])
