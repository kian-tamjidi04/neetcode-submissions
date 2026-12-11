class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numFreqMap = {}

        # Counter for # of each number
        for n in nums:
            numFreqMap[n] = 1 + numFreqMap.get(n, 0)

        freqArr = [[] for i in range(len(nums) + 1)]

        for n, c in numFreqMap.items():
            freqArr[c].append(n)

        res = []
        for i in range(len(freqArr) - 1, -1, -1):
            for n in freqArr[i]:
                res.append(n)
                k -= 1
                if k == 0:
                    return res