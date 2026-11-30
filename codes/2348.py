# Given an integer array nums, return the number of subarrays filled with 0.
# A subarray is a contiguous non-empty sequence of elements within an array.

# https://leetcode.com/problems/number-of-zero-filled-subarrays/

class Solution(object):
    def zeroFilledSubarray(self, nums):
        return reduce(lambda x,y: (x[0], x[1]+1) if y == 0 else (x[0] + x[1]*(x[1]+1), 0), nums + [-1], (0,0))[0] // 2
