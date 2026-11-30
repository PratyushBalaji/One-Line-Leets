# You are given a string s consisting of lowercase English letters.
# Construct a binary string by replacing each character in s with the 8-bit binary representation of its ASCII value, including leading zeros, while preserving the original order of the characters.
# Return true if the resulting binary string is a palindrome.
# Otherwise, return false.

# https://leetcode.com/problems/check-ascii-palindromic/

# Beats 100% in runtime and memory!
class Solution(object):
    def isPalindromic(self, s):
        return all(str(bin(255 ^ ord(s[i])))[2:] == str(bin(255 ^ ord(s[-i-1])))[2:][::-1] for i in range((len(s)+1)//2))
