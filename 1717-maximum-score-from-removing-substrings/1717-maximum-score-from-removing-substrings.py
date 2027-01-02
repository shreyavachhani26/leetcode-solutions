class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        total = 0

        if x >= y:
            first = "ab"
            second = "ba"
            first_score = x
            second_score = y
        else:
            first = "ba"
            second = "ab"
            first_score = y
            second_score = x

        stack = []

        for ch in s:
            if stack and stack[-1] + ch == first:
                stack.pop()
                total += first_score
            else:
                stack.append(ch)

        new_stack = []

        for ch in stack:
            if new_stack and new_stack[-1] + ch == second:
                new_stack.pop()
                total += second_score
            else:
                new_stack.append(ch)

        return total