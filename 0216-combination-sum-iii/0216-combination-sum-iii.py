class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        lst = [1,2,3,4,5,6,7,8,9]
        result = []
        subset = []
        def backtrack(i,sum):
            if len(subset) == k:
                if sum == n:
                    result.append(subset.copy())
                return
            if i>=9:
                return
            if sum>n:
                return 

            subset.append(lst[i])
            total = sum+lst[i]
            backtrack(i+1,total)

            subset.pop()
            backtrack(i+1,sum)
        backtrack(0,0)
        return result


