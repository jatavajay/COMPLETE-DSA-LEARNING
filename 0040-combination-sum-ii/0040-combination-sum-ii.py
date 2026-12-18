class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []
        subset = []
        def backtrack(i, total):
            if total == target:
                result.append(subset.copy())
                return
            if i >= len(candidates) or total > target:
                return

            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                if total + candidates[j] > target:
                    break
                subset.append(candidates[j])
                backtrack(j + 1, total + candidates[j])
                subset.pop()
        backtrack(0, 0)
        return result