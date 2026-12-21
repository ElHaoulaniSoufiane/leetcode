class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = list()
        i = 0
        while(i < len(operations)):
            if (operations[i] == '+'):
                x = stack[-1]
                y = stack[-2]
                stack.append(x + y)
            elif (operations[i] == 'C'):
                stack.pop()
            elif (operations[i] == 'D'):
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(operations[i]))
            i += 1
        return (sum(stack))