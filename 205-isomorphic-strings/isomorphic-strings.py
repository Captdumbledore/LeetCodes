class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        
        map1 = {}
        map2 = {}

        for i in range(len(s)):
            a = s[i]; b = t[i]
            if a in map1 and map1[a] != b:
                return False
            else:
                map1[a] = b
            
            if b in map2 and map2[b] != a:
                return False
            else:
                map2[b] = a
        
        return True


        