class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closing_opening = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for char in s:
            if char in closing_opening:
                # Check for matching opening bracket
                if not stack or closing_opening[char] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        # Ensure no unmatched opening brackets remain
        return not stack