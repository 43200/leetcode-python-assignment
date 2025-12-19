class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        s = 0
        for ch in str(n):
            d = int(ch)
            product = product * d
            s = s + d
        return product - s
