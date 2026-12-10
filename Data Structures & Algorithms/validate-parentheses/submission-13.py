class Solution:
    def isValid(self, s: str) -> bool:
        # add to stack if its opening
        stack = []

        # if closing, check if top of stack is the matching opening 
        for p in s:
            match p:
                case "{":
                    stack.append(p)

                case "[":
                    stack.append(p)

                case "(":
                    stack.append(p)
                
                case "}":
                    if len(stack) == 0 or stack[-1] != "{": return False
                    stack.pop()

                case "]":
                    if len(stack) == 0 or stack[-1] != "[": return False
                    stack.pop()

                case ")":
                    if len(stack) == 0 or stack[-1] != "(": return False
                    stack.pop()


        # true if stack size == 0 else false
        return len(stack) == 0