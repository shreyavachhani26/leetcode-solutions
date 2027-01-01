class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        result = ""

        counts = {
            'a': a,
            'b': b,
            'c': c
        }

        while True:
            added = False

            for ch in sorted(counts, key=lambda x: counts[x], reverse=True):
                if counts[ch] == 0:
                    continue

                if len(result) >= 2 and result[-2:] == ch * 2:
                    continue

                result += ch
                counts[ch] -= 1
                added = True
                break

            if not added:
                break

        return result