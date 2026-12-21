class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        my_hash = dict()
        i = 0
        while(i < len(nums)):
            if (nums[i] not in my_hash):
                my_hash[nums[i]] = 1
            else:
                my_hash[nums[i]] += 1
            i += 1
        max_maj = max(my_hash, key=my_hash.get)
        return (max_maj)