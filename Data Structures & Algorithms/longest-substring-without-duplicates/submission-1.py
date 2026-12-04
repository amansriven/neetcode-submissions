class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        
        best = 1
        l, r = 0, 1

        while r < len(s):
            if s[l] != s[r]:
                curr = 0
                seen = set()
                while r < len(s):
                    if s[r] not in seen:
                        seen.add(s[r])
                        curr += 1
                    else:
                        l = r
                    r += 1
                best = max(best, curr)
            else:
                r += 1

        return best
