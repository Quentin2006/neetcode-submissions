class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        for tok in tokens:
            match tok:
                case "+":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(a + b)
                case "*":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(a * b)
                case "-":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(a - b)
                case "/":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(int(float(a) / b))
                case _:
                    stack.append(int(tok))

        return int(stack[-1])