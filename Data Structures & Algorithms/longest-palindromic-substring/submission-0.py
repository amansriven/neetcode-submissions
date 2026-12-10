class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = 0
        res = ""

        def pal(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > best:
                    best = r - l + 1
                    res = s[l : r + 1]
                l, r = l - 1, r + 1


        for i in range(len(s)):
            l = r = i
            
            # odd palis
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > best:
                    best = r - l + 1
                    res = s[l : r + 1]
                l, r = l - 1, r + 1
            
            # for even len palis
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > best:
                    best = r - l + 1
                    res = s[l : r + 1]
                l, r = l - 1, r + 1
        return res
            

