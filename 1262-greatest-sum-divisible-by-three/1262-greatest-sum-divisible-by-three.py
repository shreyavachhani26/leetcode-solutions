class Solution:
    def maxSumDivThree(self, nums: list[int]) -> int:
        total = sum(nums)

        remainder1 = []
        remainder2 = []

        for num in nums:
            if num % 3 == 1:
                remainder1.append(num)
            elif num % 3 == 2:
                remainder2.append(num)

        remainder1.sort()
        remainder2.sort()

        if total % 3 == 0:
            return total

        if total % 3 == 1:
            remove1 = remainder1[0] if remainder1 else float('inf')
            remove2 = sum(remainder2[:2]) if len(remainder2) >= 2 else float('inf')
            return total - min(remove1, remove2)

        if total % 3 == 2:
            remove1 = sum(remainder1[:2]) if len(remainder1) >= 2 else float('inf')
            remove2 = remainder2[0] if remainder2 else float('inf')
            return total - min(remove1, remove2) 