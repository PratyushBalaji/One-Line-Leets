# You are given a string moves consisting of the characters 'U', 'D', 'L', 'R', and '_'.
# Starting from the origin (0, 0), each character represents one move on a 2D plane:
#     'U': Move up by 1 unit.
#     'D': Move down by 1 unit.
#     'L': Move left by 1 unit.
#     'R': Move right by 1 unit.
#     '_': Can be independently replaced with any one of 'U', 'D', 'L', or 'R'.
# Return the maximum Manhattan distance from the origin that can be achieved after all moves have been performed.

# https://leetcode.com/problems/maximum-manhattan-distance-after-all-moves/

class Solution(object):
    def maxDistance(self, moves):
        return (lambda r: abs(r[0]) + abs(r[1]) + r[2])(reduce(lambda s,m: (s[0] + (-1 if m == 'L' else 1 if m == 'R' else 0), s[1] + (1 if m == 'U' else -1 if m == 'D' else 0), s[2] + (1 if m == '_' else 0)), moves, (0,0,0)))
