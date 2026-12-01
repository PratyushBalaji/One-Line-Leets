# Given an array of integers arr and an integer k.
# Find the least number of unique integers after removing exactly k elements.

# https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/

class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        return sum(1 for i in accumulate(sorted(Counter(arr).values())) if k < i)
