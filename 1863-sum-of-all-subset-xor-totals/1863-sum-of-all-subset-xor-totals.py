class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        result = []
        subset = []
        def backtrack(i):
            if i>=len(nums):
                result.append(subset.copy())
                return
            subset.append(nums[i])
            backtrack(i+1)
            subset.pop()
            backtrack(i+1)
        backtrack(0)
        sum = 0
        for st in result:
            Xr = 0
            for sst in st:
                Xr ^= sst
            sum += Xr
        return sum 