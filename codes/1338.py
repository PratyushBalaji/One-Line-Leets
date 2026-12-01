# You are given an integer array arr.
# You can choose a set of integers and remove all the occurrences of these integers in the array.
# Return the minimum size of the set so that at least half of the integers of the array are removed.

# https://leetcode.com/problems/reduce-array-size-to-the-half/

class Solution:
    def minSetSize(self, arr):
        return next(x+1 for x, i in enumerate(accumulate(sorted(Counter(arr).values(), reverse=True))) if i >= len(arr) - len(arr)//2)
