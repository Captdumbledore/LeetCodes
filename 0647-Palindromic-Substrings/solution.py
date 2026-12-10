class Solution(object):
    def countSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = s.upper()
        j = len(s)
        cnt = 0
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                if(s[i:j] == s[i:j][::-1]):
                    cnt += 1

        return cnt           
        
                 