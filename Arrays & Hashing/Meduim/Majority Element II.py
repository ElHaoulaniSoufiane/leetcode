class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        nums = sorted(nums)
        tmp = 0
        res = list()
        i = 0
        while (i < len(nums)):
            if (i == 0):
                tmp = 1
            elif (nums[i] == nums[i - 1]):
                tmp += 1
            else:
                if (tmp > int(len(nums) / 3)):
                    res.append(nums[i - 1])
                tmp = 1
            i += 1
        if (tmp > int(len(nums) / 3)):
            res.append(nums[i - 1])
        return (res)