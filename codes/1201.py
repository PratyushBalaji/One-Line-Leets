# An ugly number is a positive integer that is divisible by a, b, or c.
# Given four integers n, a, b, and c, return the nth ugly number.

# https://leetcode.com/problems/ugly-number-iii/

# Beats 100% in runtime and memory!
class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        return (lambda t: (lambda s: reduce(lambda (l, r), y: (s.append(0),(lambda m: (l, m) if t(m) >= n else (m + 1, r))((l + r) // 2))[1] if l < r else (l, r),s,(0, min(a, b, c) * n)))([0]))((lambda gcd: (lambda lcm: (lambda l1,l2,l3,l4: (lambda x: x//a + x//b + x//c - x//l1 - x//l2 - x//l3 + x//l4))(lcm(a,b),lcm(a,c),lcm(b,c),lcm(lcm(a,b),c)))(lambda a,b : a // gcd(a,b) * b))((lambda f: f(f))(lambda f: lambda a, b: f(f)(b, a % b) if b else abs(a)))) [0]
