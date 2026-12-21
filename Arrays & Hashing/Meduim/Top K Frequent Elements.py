class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        my_hash = dict()
        i = 0
        while(i < len(nums)):
            if (nums[i] not in my_hash):
                my_hash[nums[i]] = 1
            else:
                my_hash[nums[i]] += 1
            i += 1
        my_list = list()
        i = 0
        while (i < k):
            my_list.append(max(my_hash, key=my_hash.get))
            my_hash.pop(max(my_hash, key=my_hash.get))
            i += 1
        return my_list