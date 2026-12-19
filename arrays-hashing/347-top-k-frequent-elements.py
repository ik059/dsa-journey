class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # O(n log n)
        # counts = {}
        # for i,f in enumerate(nums):
        #     if f not in counts:
        #         counts[f] = 1
        #     else:
        #         counts[f] = counts[f] + 1
        # ordered = sorted(counts,key=counts.get, reverse=True)   
        # print(ordered[:k])
        # return ordered[:k]

        #Bucket Version
        counts = {}
        for i,f in enumerate(nums):
            if f not in counts:
                counts[f] = 1
            else:
                counts[f] = counts[f] + 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for num,c in counts.items():
            buckets[c].append(num)
        result = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)
            
            if len(result) == k:
                return result
            
        