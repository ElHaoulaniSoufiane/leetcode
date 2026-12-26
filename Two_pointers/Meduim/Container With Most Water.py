class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        top_min = 0
        max_sum = 0
        tmp_sum = 0
        wight = len(height) - 1
        while (left <= right):
            tmp_sum = wight * min(height[left], height[right])
            if (tmp_sum > max_sum):
                max_sum = tmp_sum
            if (height[left] > height[right]):
                right -= 1
            elif (height[left] <= height[right]):
                left += 1
            wight -= 1
        return (max_sum)
