class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen = set()
        i = 0
        while (i < len(nums)):
            if (nums[i] not in seen):
                seen.add(nums[i])
            i += 1
        k = len(seen)
        seen = sorted(list(seen))
        i = 0
        while(i < k):
            nums[i] = seen[i]
            i += 1
        return k