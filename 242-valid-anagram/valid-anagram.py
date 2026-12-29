class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        list1 = list(s)
        list2 = list(t)

        dict1 = {}
        dict2 = {}

        for ele in list1:
            if ele in dict1:
                dict1[ele] += 1
            else:
                dict1[ele] = 1
        
        for ele in list2:
            if ele in dict2:
                dict2[ele] += 1
            else:
                dict2[ele] = 1
        
        if dict1 == dict2:
            return True
        else:
            return False

        