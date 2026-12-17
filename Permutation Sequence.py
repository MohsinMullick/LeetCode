class Solution(object):
    def getPermutation(self, n, k):
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i

        digits = [str(i) for i in range(1, n + 1)]
        k -= 1
        res = []

        for i in range(n, 0, -1):
            idx = k // fact[i - 1]
            res.append(digits.pop(idx))
            k %= fact[i - 1]

        return "".join(res)