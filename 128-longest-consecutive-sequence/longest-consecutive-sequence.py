class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        currset = set(nums)
        currmax = 0
        for num in currset:
            if num - 1 not in currset:
                currnum = num
                maxval = 0
                while currnum in currset:
                    currnum += 1
                    maxval += 1
                currmax = max(currmax,maxval)   


        return currmax     