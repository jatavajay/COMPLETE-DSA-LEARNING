class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i = 0
        zeros = 0
        maxi = 0
        j = 0
        n = len(nums)

        while j < n:
            if nums[j]==0:
                zeros+=1
            if zeros > k:
                if nums[i]==0:
                    zeros-=1
                i+=1
            if zeros<=k:
                maxi = max(maxi,j-i+1)
            j+=1
        return maxi