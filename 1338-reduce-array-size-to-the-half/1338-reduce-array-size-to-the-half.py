class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        count = {}

        for num in arr:
            count[num] = count.get(num, 0) + 1

        frequencies = sorted(count.values(), reverse=True)

        removed = 0
        result = 0
        target = len(arr) // 2

        for freq in frequencies:
            removed += freq
            result += 1

            if removed >= target:
                break

        return result