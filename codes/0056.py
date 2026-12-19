# Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.

# https://leetcode.com/problems/merge-intervals/

class Solution(object):
    def merge(self, intervals):
        return (lambda o: o[0]+[o[1]])((lambda s: reduce(lambda x, y: (x[0] + [x[1]], y) if x[1][1] < y[0] else (x[0], [x[1][0], max(x[1][1], y[1])]), s[1:], ([],s[0])))(sorted(intervals)))
