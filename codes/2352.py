# Given a 0-indexed n x n integer matrix grid, return the number of pairs (ri, cj) such that row ri and column cj are equal.
# A row and column pair is considered equal if they contain the same elements in the same order (i.e., an equal array).

# https://leetcode.com/problems/equal-row-and-column-pairs/

# Beats 100% in runtime!
class Solution(object):
    def equalPairs(self, grid):
        return (lambda rows, cols: sum(rows.get(i,0)*cols[i] for i in cols.keys()))(Counter(map(tuple, grid)), Counter(map(tuple, zip(*grid))))
