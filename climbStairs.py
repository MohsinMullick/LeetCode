class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        prev, curr = 1, 1

        for _ in range(2, n + 1):
            prev, curr = curr, prev + curr

        return curr