class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = list()
        i = 0
        while (i < len(tokens)):
            x1 = 0
            x2 = 0
            if (not stack):
                stack.append(int(tokens[i]))
            elif (tokens[i] == "+"):
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(int(x2 + x1))   
            elif (tokens[i] == "-"):
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(int(x2 - x1))
            elif (tokens[i] == '*'):
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(int(x2 * x1))
            elif (tokens[i] == '/'):
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(int(x2 / x1))
            else:
                stack.append(int(tokens[i]))
            i += 1
        return (sum(stack))