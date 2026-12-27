class Solution:
    def smallestRangeII(self, nums: list[int], k: int) -> int:
        nums.sort()

        n = len(nums)
        answer = nums[-1] - nums[0]

        for i in range(n - 1):
            maximum = max(nums[i] + k, nums[-1] - k)
            minimum = min(nums[0] + k, nums[i + 1] - k)

            answer = min(answer, maximum - minimum)

        return answer