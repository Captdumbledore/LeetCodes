class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        maxsum = currsum = sum(nums[:k])

        for i in range(k,len(nums)):
            currsum += nums[i] - nums[i-k]
            maxsum = max(maxsum,currsum)
        
        return float(maxsum)/k