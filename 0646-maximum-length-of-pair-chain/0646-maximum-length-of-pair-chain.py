class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        
        pairs.sort(key=lambda x: x[1])

        count = 0
        last_end = float('-inf')

        for left, right in pairs:

            if left > last_end:
                count += 1
                last_end = right

        return count