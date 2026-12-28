class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i = 0
        j = 0
        while (i < len(haystack)):
            j = 0
            if (i < len(haystack) and haystack[i] == needle[j]):
                save = i
                while (i < len(haystack) and j < len(needle) and haystack[i] == needle[j]):
                    j += 1
                    i += 1
                if (j == len(needle)):
                    return save
                i = save
            i += 1
        return -1

