class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        dictnum = {
            '2': "abc", '3': "def", '4': "ghi", '5': "jkl",
            '6': "mno", '7': "pqrs", '8': "tuv", '9': "wxyz"
        }
        result = []
        subset = []
        def backtrack(i,substr):
            if i>=len(digits):
                result.append("".join(subset))
                return
            for ch in dictnum[digits[i]]:
                subset.append(ch)
                backtrack(i + 1, subset)
                subset.pop()
        backtrack(0,"")
        return result