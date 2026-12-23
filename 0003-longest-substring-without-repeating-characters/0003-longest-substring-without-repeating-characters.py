class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mx = 0
        st = set()
        for i in range (len(s)):
            j=i
            while j<len(s):
                if s[j] in st:
                    st.clear()
                    break
                    
                mx = max(mx,j-i+1)
                st.add(s[j])
                j+=1
        return mx