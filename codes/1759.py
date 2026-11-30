# Given a string s, return the number of homogenous substrings of s.
# Since the answer may be too large, return it modulo 10**9 + 7.
# A string is homogenous if all the characters of the string are the same.
# A substring is a contiguous sequence of characters within a string.

# https://leetcode.com/problems/count-number-of-homogenous-substrings/

class Solution(object):
    def countHomogenous(self, s):
        return (reduce(lambda x,y: (x[0], x[1]+1, y) if y == x[2] else (x[0] + x[1]*(x[1]+1), 1, y), s+'1', (0,0,''))[0] // 2) % (10**9 + 7)
