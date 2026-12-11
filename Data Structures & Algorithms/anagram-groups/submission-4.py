class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramMap = defaultdict(list)

        for word in strs:
            wordMap = [0] * 26
            for c in word:
                wordMap[ord(c) - ord('a')] += 1

            anagramMap[tuple(wordMap)].append(word)

        res = []

        for v in anagramMap.values():
            anagrams = []
            for w in v:
                anagrams.append(w)
            res.append(anagrams)

        return res