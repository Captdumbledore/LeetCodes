class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        s = s.lower()
        currvow = 0
        maxcount = 0
        vow = {'a','e','i','o','u'}
        for i in range(0,k):
            if s[i] in vow:
                currvow += 1
        
        maxcount = currvow
        
        for i in range(k,len(s)):
            if s[i] in vow:
                currvow += 1
            if s[i-k] in vow:
                currvow -= 1
            maxcount = max(maxcount,currvow)
        
        return maxcount


        