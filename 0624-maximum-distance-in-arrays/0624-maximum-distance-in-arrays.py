class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        
        min_value = arrays[0][0]
        max_value = arrays[0][-1]

        result = 0

        for i in range(1, len(arrays)):

            current_min = arrays[i][0]
            current_max = arrays[i][-1]

            result = max(
                result,
                abs(current_max - min_value),
                abs(max_value - current_min)
            )

            min_value = min(min_value, current_min)
            max_value = max(max_value, current_max)

        return result