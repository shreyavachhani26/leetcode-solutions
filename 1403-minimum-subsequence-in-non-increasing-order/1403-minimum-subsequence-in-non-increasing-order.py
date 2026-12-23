class Solution:
    def minSubsequence(self, nums: list[int]) -> list[int]:
        
        nums.sort(reverse=True)

        total = sum(nums)
        current_sum = 0
        result = []

        for num in nums:

            result.append(num)
            current_sum += num

            if current_sum > total - current_sum:
                break

        return result