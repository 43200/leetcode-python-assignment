class Solution:
    def smallerNumbersThanCurrent(self, nums):
        result = []
        for i in range(len(nums)):
            smaller = 0
            for j in range(len(nums)):
                if nums[j] < nums[i]:
                    smaller =smaller + 1
            result.append(smaller)
        return result
