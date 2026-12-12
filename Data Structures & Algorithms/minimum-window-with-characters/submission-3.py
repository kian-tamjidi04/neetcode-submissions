class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        tMap = {}

        # Counter for all chars in t
        for c in t:
            tMap[c] = 1 + tMap.get(c, 0)

        have, need = 0, len(tMap)
        currString = {}
        
        l = 0
        resLen, res = float("infinity"), [-1, -1]

        for r in range(len(s)):
            char = s[r]

            currString[char] = 1 + currString.get(char, 0)

            if char in tMap and tMap[char] == currString[char]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                # Remove s[l]
                currString[s[l]] -= 1

                # No longer have enough desired characters if counts are unequal
                if s[l] in tMap and currString[s[l]] < tMap[s[l]]:
                    have -= 1

                l += 1

        l, r = res

        return s[l:r+1] if resLen != float("infinity") else ""




