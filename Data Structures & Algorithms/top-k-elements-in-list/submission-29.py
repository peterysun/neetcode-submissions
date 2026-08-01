from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numList = []
        freq = Counter(nums)
        sort = sorted(freq, key=freq.get, reverse = True)
        for i in range(0,k):
            numList.append(sort[i])
        return numList