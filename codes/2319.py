# A square matrix is said to be an X-Matrix if both of the following conditions hold:
#     All the elements in the diagonals of the matrix are non-zero.
#     All other elements are 0.
# Given a 2D integer array grid of size n x n representing a square matrix, return true if grid is an X-Matrix.
# Otherwise, return false.

# https://leetcode.com/problems/check-if-matrix-is-x-matrix/

# Beats 100% in runtime and memory!
class Solution(object):
    def checkXMatrix(self, grid):
        return (lambda n: all((grid[r][c] != 0) == (r == c or r == n-c-1) for r in range(n) for c in range(n)))(len(grid))
