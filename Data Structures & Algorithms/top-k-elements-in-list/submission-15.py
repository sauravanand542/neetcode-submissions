class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums)+1)]

        count = {}
        for n in nums:
            count[n] = 1+ count.get(n,0)

        for val, cnt in count.items():
            freq[cnt].append(val)

        res = []

        for i in range(len(freq)-1,-1,-1):
            for j in freq[i]:
                res.append(j)
                if len(res) ==k:
                    return res




        