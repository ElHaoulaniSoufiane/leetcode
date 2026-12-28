class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        j = 0
        k = 0
        while(j < len(nums)):
            if (nums[j] != val):
                nums[k] = nums[j]
                k += 1
            j += 1
        return k
