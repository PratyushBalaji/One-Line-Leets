# You are given an integer array nums and two integers l and r.
# Your task is to find the minimum sum of a subarray whose size is between l and r (inclusive) and whose sum is greater than 0.
# Return the minimum sum of such a subarray.
# If no such subarray exists, return -1.
# A subarray is a contiguous non-empty sequence of elements within an array.

# https://leetcode.com/problems/minimum-positive-sum-subarray/

class Solution:
    def minimumSumSubarray(self, nums, l, r):
        return (lambda a: min((a[i+j] - a[i] for i in range(len(nums)-l+1) for j in range(l,min(r+1,len(nums)-i+1)) if a[i+j] - a[i] > 0), default=-1))([0] + list(accumulate(nums)))
