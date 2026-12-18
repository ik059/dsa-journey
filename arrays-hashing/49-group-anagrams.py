class Solution:    
    def groupAnagramsvtwo(self, strs:list[str])-> list[list[str]]:
        group = {}
        for i in range(len(strs)):
            sorted_key = sorted(strs[i])
            text = ("".join(sorted_key))
            if text not in group:
                group[text] = []
            group[text].append(strs[i])
        print(group)
        return list(group.values())
        

print(Solution().groupAnagramsvtwo(["eat", "tea", "tan", "ate", "nat", "bat"]))