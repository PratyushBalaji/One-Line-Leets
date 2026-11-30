# Given an integer n, return the nth digit of the infinite integer sequence [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, ...].

# https://leetcode.com/problems/nth-digit/

# Beats 100% in runtime!
class Solution(object):
    def findNthDigit(self, n):
        return (lambda a: reduce(lambda x,y: (lambda num: (a.append(y+1), x-num*y)[1] if x > num*y else int(str(10**(y-1) + (x-1)//y)[(x-1)%y]))(10**y - 10**(y-1)), a, n))([1])
