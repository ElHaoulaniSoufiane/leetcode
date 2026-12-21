class Solution:
    def partition(self, nums, left, right):
        povit = nums[right]
        i = left
        j = left
        while(j < right):
            if (nums[j] < povit):
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
            j += 1
        nums[i] , nums[j] = nums[j], nums[i]
        return (i)
    def ft_quicksort(self, nums, left, right):
        if (left < right):
            partition = self.partition(nums, left, right)
            self.ft_quicksort(nums, left, partition - 1)
            self.ft_quicksort(nums, partition + 1, right)
    def sortColors(self, nums):
        self.ft_quicksort(nums , 0, (len(nums)-1))