class Solution:
    def encode(self, words:list[str]) -> str:
        full_string = ''
        for i,w in enumerate(words):
            full_string += str(len(w))+"#"+w
        return full_string

    def decode(self, s:str) -> list[str]:
        words = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])+j
            word = s[j+1: int(s[i:j])+j+1]
            words.append(word)
            i = length + 1
            length = 0
            
        return words
           
         

encode = Solution().encode([] )
decode = Solution().decode(encode)

print(f"Encode:{encode}")
print(f"Decode: {decode}")