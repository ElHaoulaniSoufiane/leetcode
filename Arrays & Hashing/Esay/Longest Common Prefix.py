class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        i = 0
        j = 0
        if (not strs):
            return ("")
        res = ""
        while(j < len(strs[0])):
            i = 0
            while(i < len(strs)):
                if (j >= len(strs[i]) or strs[i][j] != strs[0][j]):
                    return (res)
                i += 1
            res += strs[0][j]
            j += 1
        return res