class Solution(object):
    def combine(self, n, k):
        result = []
        path = []

        def backtrack(start):
            if len(path) == k:
                result.append(path[:])
                return

            need = k - len(path)
            for i in range(start, n - need + 2):
                path.append(i)
                backtrack(i + 1)
                path.pop()

        backtrack(1)
        return result