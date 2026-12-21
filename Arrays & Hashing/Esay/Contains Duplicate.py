class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        my_hash = dict()
        for i in range(len(nums)):
            if (nums[i] not in my_hash):
                my_hash[nums[i]] = 1
            else:
                return True
        return False
        