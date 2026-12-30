class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if len(s) < k:
            return False

        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        odd = 0

        for freq in count.values():
            if freq % 2 == 1:
                odd += 1

        return odd <= k