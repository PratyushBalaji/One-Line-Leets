# You are given an integer array nums.
# You want to maximize the number of points you get by performing the following operation any number of times:
#     Pick any nums[i] and delete it to earn nums[i] points.
# Afterwards, you must delete every element equal to nums[i] - 1 and every element equal to nums[i] + 1.
# Return the maximum number of points you can earn by applying the above operation some number of times.

# https://leetcode.com/problems/delete-and-earn/

class Solution(object):
    def deleteAndEarn(self, nums):
        return (lambda c: max(reduce(lambda s, v: ((s[1] if v == s[2] - 1 else max(s[0], s[1])) + v*c[v], max(s[0], s[1]), v), sorted(c.keys(), reverse=True), (0, 0, -1))[:2]))(Counter(nums))
