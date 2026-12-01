class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        numSet = {}

        for i, n in enumerate(nums):
            diff = target-n
            if diff in numSet:
                return[numSet.get(diff,0),i]
            numSet[n] = i 
        