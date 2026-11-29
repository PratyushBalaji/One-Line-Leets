# You are given a string s.
# A split is called good if you can split s into two non-empty strings sleft and sright where their concatenation is equal to s (i.e., sleft + sright = s) and the number of distinct letters in sleft and sright is the same.
# Return the number of good splits you can make in s.

# https://leetcode.com/problems/number-of-good-ways-to-split-a-string/

class Solution(object):
    def numSplits(self, s):
        return (lambda red: sum(1 for l, r in zip(red(s)[:-1], red(s[::-1])[::-1][1:]) if l == r))(lambda string: reduce(lambda x,y: (x[1].add(y), x[0].append(len(x[1])), x)[2], string, ([], set()))[0])
