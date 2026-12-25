class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        nums1 = list()
        i = 0
        if (k > len(nums)):
            k = k % (len(nums))
        j = len(nums) - k
        if (len(nums) == 1):
            return 
        while (j < len(nums)):
            nums1.append(nums[j])
            j += 1
        while (i < len(nums) - k):
            nums1.append(nums[i])
            i += 1
        i = 0
        while (i < len(nums)):
            nums[i] = nums1[i]
            i += 1
