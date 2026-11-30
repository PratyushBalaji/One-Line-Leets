# You are given an array of positive integers nums.
# A Fibonacci array is a contiguous sequence whose third and subsequent terms each equal the sum of the two preceding terms.
# Return the length of the longest Fibonacci subarray in nums.
# Note: Subarrays of length 1 or 2 are always Fibonacci.

# https://leetcode.com/problems/longest-fibonacci-subarray/

# Beats 100% in memory!
class Solution(object):
    def longestSubarray(self, nums):
        return reduce(lambda x,y: (lambda length: (max(x[0], length), length, x[3], y))(x[1]+1 if x[2]+x[3] == y else 2), nums[2:], (2, 2, nums[0], nums[1]))[0]
