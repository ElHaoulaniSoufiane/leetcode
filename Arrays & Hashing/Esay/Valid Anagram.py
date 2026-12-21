class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        my_hash = dict()
        if (len(s) != len(t)):
            return False 
        for i in range(len(s)):
            if (s[i] in my_hash):
                my_hash[s[i]] += 1
            else:
                my_hash[s[i]] = 1
        for j in range(len(t)):
            if (t[j] in my_hash and my_hash[t[j]] >= 1):
                my_hash[t[j]] -= 1
            else:
                return False
        return True