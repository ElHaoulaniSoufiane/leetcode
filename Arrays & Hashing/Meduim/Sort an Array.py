import random

class Solution:
    def partition(self, nums, left, right):
        pivot_index = random.randint(left, right)
        pivot = nums[pivot_index]
        lt = left      # nums[left..lt-1]  < pivot
        i = left       # nums[lt..i-1]    == pivot
        gt = right     # nums[gt+1..right] > pivot
        while i <= gt:
            if nums[i] < pivot:
                nums[lt], nums[i] = nums[i], nums[lt]
                lt += 1
                i += 1
            elif nums[i] > pivot:
                nums[i], nums[gt] = nums[gt], nums[i]
                gt -= 1
            else:
                i += 1
        return (lt, gt)

    def ft_quicksort(self, nums, left, right):
        while left < right:
            lt, gt = self.partition(nums, left, right)
            # recurse into the smaller side, loop on the larger one
            if lt - left < right - gt:
                self.ft_quicksort(nums, left, lt - 1)
                left = gt + 1
            else:
                self.ft_quicksort(nums, gt + 1, right)
                right = lt - 1

    def sortArray(self, nums: list[int]) -> list[int]:
        self.ft_quicksort(nums, 0, len(nums) - 1)
        return (nums)
