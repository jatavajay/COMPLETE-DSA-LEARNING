class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []
        self.backtrack(subset ,result, nums,0)
        return result
    def backtrack(self, subset, result ,nums,ind):
        if ind>=len(nums):
            result.append(subset.copy())
            return 
        subset.append(nums[ind])
        self.backtrack(subset,result,nums,ind+1)

        subset.pop()
        self.backtrack(subset,result,nums,ind+1)