class Solution:
    def validPalindrome(self, s: str) -> bool:
        x = 1
        s = s.lower()
        left = 0
        right = len(s) - 1
        while(left < right):
            if (s[left].isalnum() and s[right].isalnum()):
                if (s[left] == s[right]):
                    left += 1
                    right -= 1
                else:
                    a = s[left+1:right+1]
                    b = s[left:right]
                    return a== a[::-1] or b == b[::-1]
            if (not s[left].isalnum()):
                left += 1
            if (not s[right].isalnum()):
                right -= 1
        return True