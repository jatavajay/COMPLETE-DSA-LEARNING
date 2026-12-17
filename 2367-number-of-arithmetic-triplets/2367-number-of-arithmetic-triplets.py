class Solution(object):
    def arithmeticTriplets(self, nums, diff):
        """
        :type nums: List[int]
        :type diff: int
        :rtype: int
        """
        count = 0
        k = len(nums)-1
        while k>=2:
            for i in range (k-1):
                for j in range (i+1,k):
                    if nums[j] - nums[i] == diff and nums[k] - nums[j] == diff:
                        count+=1
            k-=1
        return count

        