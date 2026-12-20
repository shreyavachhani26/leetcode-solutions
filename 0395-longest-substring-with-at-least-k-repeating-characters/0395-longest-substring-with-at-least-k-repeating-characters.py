class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        
        if len(s) < k:
            return 0

        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in count:
            if count[ch] < k:

                parts = s.split(ch)

                answer = 0

                for part in parts:
                    answer = max(answer, self.longestSubstring(part, k))

                return answer

        # If every character appears at least k times
        return len(s)