class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = {}

        for card in hand:
            count[card] = count.get(card, 0) + 1

        for card in sorted(count):
            if count[card] > 0:
                groups = count[card]

                for num in range(card, card + groupSize):
                    if count.get(num, 0) < groups:
                        return False

                    count[num] -= groups

        return True