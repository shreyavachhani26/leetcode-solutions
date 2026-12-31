class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        sorted_nums = sorted(nums)

        left = 0
        right = len(nums) - 1

        while left < len(nums):
            if nums[left] != sorted_nums[left]:
                break
            left += 1

        while right >= 0:
            if nums[right] != sorted_nums[right]:
                break
            right -= 1

        if left >= right:
            return 0

        return right - left + 1