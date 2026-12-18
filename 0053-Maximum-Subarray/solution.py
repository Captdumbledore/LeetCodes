class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        currmax = globalmax = nums[0]
        for i in range(1,len(nums)):
            currmax = max(nums[i],currmax+nums[i])
            globalmax = max(globalmax,currmax) 


        return globalmax      
