class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i, token in enumerate(tokens):
            match token:
                case '+':
                    n2 = stack.pop()
                    n1 = stack.pop()
                    stack.append(n1 + n2)
                case '-':
                    n2 = stack.pop()
                    n1 = stack.pop()
                    stack.append(n1 - n2)
                case '*':
                    n2 = stack.pop()
                    n1 = stack.pop()
                    stack.append(n1 * n2)
                case '/':
                    n2 = stack.pop()
                    n1 = stack.pop()
                    stack.append(int(n1 / n2))
                case _:
                    stack.append(int(token))
            # print(stack)
        return stack[-1]