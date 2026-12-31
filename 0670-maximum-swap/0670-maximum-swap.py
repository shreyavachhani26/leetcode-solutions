class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))

        for i in range(len(digits)):
            max_index = i

            for j in range(i + 1, len(digits)):
                if digits[j] >= digits[max_index]:
                    max_index = j

            if digits[max_index] > digits[i]:
                digits[i], digits[max_index] = digits[max_index], digits[i]
                break

        return int(''.join(digits))