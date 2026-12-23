class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        stack = []
        res = [-1]*n
        
        for i in range (n*2-1,-1,-1):
            while stack and stack[-1]<=nums[i%n]:
                stack.pop()
            if i<n and stack:
                res[i] = stack[-1]
            stack.append(nums[i%n])
        return res
