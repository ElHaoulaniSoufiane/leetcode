class Solution:
    def isValid(self, s: str) -> bool:
        stack = list()
        if (len(s) == 1):
            return False
        i = 0
        while (i < len(s)):
            if (not stack):
                stack.append(s[i])
            elif (s[i] == '(' or s[i] == '[' or s[i] == '{'):
                stack.append(s[i])
            else:
                if (s[i] == ')' and '(' == stack[-1]):
                    stack.pop()
                elif (s[i] == ']' and '[' == stack[-1]):
                    stack.pop()
                elif (s[i] == '}' and '{' == stack[-1]):
                    stack.pop()
                else:
                    return False
            i += 1
        if (stack):
            return False
        return True