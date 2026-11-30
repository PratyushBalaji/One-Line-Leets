# Given a binary string s, return the number of substrings with all characters 1's.
# Since the answer may be too large, return it modulo 10**9 + 7.

# https://leetcode.com/problems/number-of-substrings-with-only-1s/

class Solution(object):
    def numSub(self, s):
        return (reduce(lambda x,y: (x[0], x[1]+1) if y == '1' else (x[0] + x[1]*(x[1]+1), 0), s+'0', (0,0))[0] // 2) % (10**9 + 7)
