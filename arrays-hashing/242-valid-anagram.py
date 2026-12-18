class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # LeetCode 242 - Valid Anagram
        # Time: O(n), Space: O(1)
        if len(s) != len(t):
            return False
        s_count = {}
        t_count = {}
        for i in range(len(s)):
            if s[i] in s_count:
                s_count[s[i]] = s_count[s[i]] + 1
            else:
                s_count[s[i]] = 1
        for i in range(len(t)):
            if t[i] in t_count:
                t_count[t[i]] = t_count[t[i]] + 1
            else:
                t_count[t[i]] = 1
        anagram = s_count == t_count
        return anagram
        