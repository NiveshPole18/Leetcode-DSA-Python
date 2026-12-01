from collections import Counter

class Solution:
    def isNStraightHand(self, hand, groupSize):
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for card in sorted(count):
            if count[card] > 0:
                needed = count[card]

                for num in range(card, card + groupSize):
                    if count[num] < needed:
                        return False

                    count[num] -= needed

        return True