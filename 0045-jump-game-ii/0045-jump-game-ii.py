class Solution:
    def jump(self, nums: list[int]) -> int:
        left,right=0,0
        jump = 0
        while right <len(nums)-1:
            farthest = 0
            for i in range (left ,right+1):
                farthest = max(farthest,nums[i]+i)
            left+=1
            right = farthest
            jump+=1
        return jump