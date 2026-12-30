class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dict1 = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in dict1:
                return [i,dict1[diff]]
            dict1[nums[i]] = i