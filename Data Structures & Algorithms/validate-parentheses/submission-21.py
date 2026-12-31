class Solution:
    def isValid(self, s: str) -> bool:
        # when seeing a closing bracket, the last thing seen should be its opening bracket
        stack = []

        closing = set(')]}')
        closing_opening = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }

        for char in s:
            if char in closing:
                if not stack or closing_opening[char] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return True if not stack else False