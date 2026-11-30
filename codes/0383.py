# Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.
# Each letter in magazine can only be used once in ransomNote.

# https://leetcode.com/problems/ransom-note/

class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        return (lambda c1, c2: all(c2[i] >= c1[i] for i in c1.keys()))(Counter(ransomNote), Counter(magazine))
