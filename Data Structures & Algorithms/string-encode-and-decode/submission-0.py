class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_strings = []
        for word in strs:
            encoded_strings.append(str(len(word)) + '#' + word)
        return "".join(encoded_strings)
            

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#": 
                j +=1
            n = int(s[i:j])
            result.append(s[j+1: j+ 1 + n])
            i = j+ 1 + n
        return result

