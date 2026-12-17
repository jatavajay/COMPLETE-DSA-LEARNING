class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = []
        nums.sort()

        i = 0

        while i < len(nums)-2:
            j = i+1
            k = len(nums)-1

            while j < k:
                s = nums[i]+nums[j]+nums[k]

                if s == 0:
                    triplet = [nums[i], nums[j], nums[k]]

                    if triplet not in result:
                        result.append(triplet)

                    j += 1
                    k -= 1

                elif s > 0:
                    k -= 1

                else:
                    j += 1

            i += 1

        return result