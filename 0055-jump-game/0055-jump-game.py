class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        mx=0
        for i in range (n):
            if i>mx:
                return False
            mx = max(mx,nums[i]+i)
        return True
