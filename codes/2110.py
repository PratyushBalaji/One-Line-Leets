# You are given an integer array prices representing the daily price history of a stock, where prices[i] is the stock price on the ith day.
# A smooth descent period of a stock consists of one or more contiguous days such that the price on each day is lower than the price on the preceding day by exactly 1.
# The first day of the period is exempted from this rule.
# Return the number of smooth descent periods.

# https://leetcode.com/problems/number-of-smooth-descent-periods-of-a-stock/

# Beats 100% in memory!
class Solution(object):
    def getDescentPeriods(self, prices):
        return reduce(lambda x,y: (x[0], x[1]+1, y) if y == x[2]-1 else (x[0] + x[1]*(x[1]+1), 1, y), prices+[-1], (0,0,-1))[0] // 2
