class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        valid_par = {
            "}":"{",
            ")":"(",
            "]":"["
        }

        opening = "([{"
        closing = ")]}"

        if len(s) < 2:
            return False

        for i in range(len(s)):
            if s[i] in opening:
                stack.append(s[i])
            elif s[i] in closing:
                if len(stack) > 0 and valid_par[s[i]] == stack[-1]:
                    stack.pop()
                else:
                    return False
        if len(stack) != 0:
            return False
        else:
            return True