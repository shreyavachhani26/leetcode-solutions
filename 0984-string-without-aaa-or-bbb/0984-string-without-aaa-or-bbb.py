class Solution:
    def strWithout3a3b(self, a: int, b: int) -> str:
        result = ""

        while a > 0 or b > 0:
            if a > b:
                if len(result) >= 2 and result[-2:] == "aa":
                    result += "b"
                    b -= 1
                else:
                    result += "a"
                    a -= 1
            else:
                if len(result) >= 2 and result[-2:] == "bb":
                    result += "a"
                    a -= 1
                else:
                    result += "b"
                    b -= 1

        return result