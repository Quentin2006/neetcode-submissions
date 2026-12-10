class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        for tok in tokens:
            print(stack, tok)
            match tok:
                case "+":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(a + b)
                case "*":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(a * b)
                case "-":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(a - b)
                case "/":
                    a = stack.pop()
                    b = stack.pop()
                    stack.append(a // b)
                case _:
                    stack.append(int(tok))

        return int(stack[-1])