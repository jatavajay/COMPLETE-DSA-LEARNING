class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}
        ans = 0

        for i, ch in enumerate(s):
            prev = last.get(ch, -1)

            ans += (i - prev) * (n - i)

            last[ch] = i

        return ans