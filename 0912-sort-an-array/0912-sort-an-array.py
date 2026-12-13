class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        if len(nums)<=1:
            return nums
        mid = len(nums)//2
        leftArr = nums[:mid]
        rightArr = nums[mid:]
        left = self.sortArray(leftArr)
        right = self.sortArray(rightArr)
        return self.merge(left,right)
    def merge(self, left, right):
        mrg = []
        m , n = len(left), len(right)
        i,j = 0,0
        while (i<m and j<n):
            if left[i]<=right[j]:
                mrg.append(left[i])
                i+=1
            else:
                mrg.append(right[j])
                j+=1
        while i<m:
            mrg.append(left[i])
            i+=1
        while j<n:
            mrg.append(right[j])
            j+=1
        return mrg