class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            length = len(s)
            res += str(length) + "#" + s

        return res

    def decode(self, s: str) -> List[str]:
        res = []

        i = 0

        while i < len(s):
            length = ""

            while s[i].isdigit():
                length += s[i]
                i += 1

            numLen = int(length)
            i += 1 # ignore "#"
            word = ""
            
            for j in range(i, i + numLen):
                word += s[j]

            res.append(word)
            i += numLen

        return res
