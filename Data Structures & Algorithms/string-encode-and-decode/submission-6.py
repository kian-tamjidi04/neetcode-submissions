class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            length = str(len(word))
            res += length + "#" + word
        return res

    def decode(self, s: str) -> List[str]:
        res = []

        i = 0

        while i < len(s):
            length = ""
            while s[i] != "#":
                length += s[i]
                i += 1

            i += 1
            word = ""
            for j in range(i, i + int(length)):
                word += s[j]
            
            res.append(word)
            i = i + int(length)
        
        return res