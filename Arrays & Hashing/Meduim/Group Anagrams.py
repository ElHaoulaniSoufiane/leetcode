class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        my_hash = dict()
        i = 0
        while(i < len(strs)):
            sorte = tuple(sorted(strs[i]))
            if (sorte in my_hash):
                my_hash[sorte].append(strs[i])
            else:
                my_hash[sorte] = [strs[i]]
            i += 1
        return list((my_hash.values()))