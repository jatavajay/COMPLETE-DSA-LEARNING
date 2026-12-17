class Solution(object):
    def minimumSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        ans = float('inf')

        for j in range(1, n-1):
            left = min(nums[:j])
            right = min(nums[j+1:])

            if left < nums[j] and right < nums[j]:
                ans = min(ans, left + nums[j] + right)

        return ans if ans != float('inf') else -1
        