class Solution:
    def findNumbers(self, nums):
        count= 0
        for n in nums:
            s = str(n)
            if len(s) % 2== 0:
                count =count + 1       
        return count
