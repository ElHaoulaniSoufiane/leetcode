class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        words = sorted(words)
        my_hash = dict()
        i = 0
        while (i < len(words)):
            if (words[i] in my_hash):
                my_hash[words[i]] += 1
            else:
                my_hash[words[i]] = 1
            i += 1
        res = list()
        i = 0
        while (i < k):
            value = max(my_hash, key=my_hash.get)
            res.append(value)
            my_hash.pop(value)
            i += 1
        return res