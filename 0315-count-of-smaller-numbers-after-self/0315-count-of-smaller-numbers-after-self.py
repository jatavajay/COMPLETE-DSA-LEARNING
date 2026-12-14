class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        arr = [(val, i) for i, val in enumerate(nums)]
        ans = [0] * len(nums)

        self.mergeSort(arr, ans)
        return ans

    def mergeSort(self, arr, ans):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self.mergeSort(arr[:mid], ans)
        right = self.mergeSort(arr[mid:], ans)

        return self.merge(left, right, ans)

    def merge(self, left, right, ans):
        res = []
        i, j = 0, 0
        count = 0

        while i < len(left) and j < len(right):
            if left[i][0] <= right[j][0]:
                ans[left[i][1]] += count
                res.append(left[i])
                i += 1
            else:
                res.append(right[j])
                count += 1
                j += 1

        while i < len(left):
            ans[left[i][1]] += count
            res.append(left[i])
            i += 1

        while j < len(right):
            res.append(right[j])
            j += 1

        return res