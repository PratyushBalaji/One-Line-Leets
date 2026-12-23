# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.

# https://leetcode.com/problems/valid-parentheses/

class Solution(object):
    def isValid(self, s):
        return len(reduce(lambda x,y: (x.append(y) if y in '[({' else x.pop() if len(x) > 0 and 0 < ord(y) - ord(x[-1]) < 3 else x.append('x'), x)[1], s, [])) == 0
