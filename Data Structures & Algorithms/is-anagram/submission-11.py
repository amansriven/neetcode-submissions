class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not s and not t:
            return True

        abc = [0] * 26
        for c in s:
            abc[ord(c) - ord('a')] += 1
        for c in t:
            abc[ord(c) - ord('a')] -= 1

        for val in abc:
            if val != 0:
                return False

        return True
        
        