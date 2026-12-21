class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        my_hash = dict()
        j = 1
        i = 0
        while(i < len(nums)):
            my_hash[nums[i]] = 1
            i += 1
        i = 0
        while(i < len(nums)):
            if (j in my_hash):
                j += 1
            else:
                return j
