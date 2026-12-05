class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        pairs = {")": "(", "}": "{", "]": "["}

        for c in s:
            if c in pairs:
                if not stack or stack[-1] != pairs[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)
        return False if stack else True