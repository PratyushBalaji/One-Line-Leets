# You are given an integer array cards where cards[i] represents the value of the ith card.
# A pair of cards are matching if the cards have the same value.
# Return the minimum number of consecutive cards you have to pick up to have a pair of matching cards among the picked cards.
# If it is impossible to have matching cards, return -1.

# https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/

class Solution(object):
    def minimumCardPickup(self, cards):
        return (lambda x: -1 if x == float('inf') else x + 1)(min(i[0] for i in reduce(lambda d, (x,i): (d.update({i: (min(d[i][0], x-d[i][1]), x) if i in d else (float('inf'), x)}), d)[1], enumerate(cards), {}).values()))
