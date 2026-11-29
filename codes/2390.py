# You are given a string s, which contains stars *.
# In one operation, you can:
#     Choose a star in s.
#     Remove the closest non-star character to its left, as well as remove the star itself.
# Return the string after all stars have been removed.
# Note:
#     The input will be generated such that the operation is always possible.
#     It can be shown that the resulting string will always be unique.

# https://leetcode.com/problems/removing-stars-from-a-string/

# Beats 100% in memory!
class Solution(object):
    def removeStars(self, s):
        return reduce(lambda x, c: x[:-1] if c == "*" else x+c, s)
