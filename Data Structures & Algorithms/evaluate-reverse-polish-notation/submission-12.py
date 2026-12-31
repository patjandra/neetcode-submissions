class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # iterate, add integers to stack
        # once see operator, take top two integers and handle accordingly, put in stack

        operators = set("+-*/")
        stack = []

        for tok in tokens:
            if tok not in operators:
                stack.append(int(tok))
            else:
                num2 = stack.pop()
                num1 = stack.pop()

                if tok == "+":
                    stack.append(num1 + num2)
                elif tok == "-":
                    stack.append(num1 - num2)
                elif tok == "*":
                    stack.append(num1 * num2)
                else:
                    stack.append(int(num1 / num2))

        return stack[0]