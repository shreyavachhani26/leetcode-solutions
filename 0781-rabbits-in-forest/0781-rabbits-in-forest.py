class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        count = {}
        total = 0

        for answer in answers:
            count[answer] = count.get(answer, 0) + 1

        for answer, frequency in count.items():
            group_size = answer + 1

            groups = (frequency + group_size - 1) // group_size

            total += groups * group_size

        return total