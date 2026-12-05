class Solution:
    def isValid(self, s: str) -> bool:
        st = deque()
        chars = {}
        chars['('] = ')'
        chars['{'] = '}'
        chars['['] = ']'
        end = {'}', ')', ']'}

        for c in s:
            if c in chars:
                st.append(c)
            if c in end:
                if st.empty() or chars[st.pop()] != c:
                    return False

        return True