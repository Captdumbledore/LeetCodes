class Solution(object):
    def num_check(self,n):
        sum = 0
        while n != 0:
            num = n%10
            sum += num*num
            n = n // 10
        
        return sum

    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        i = 10
        num = n
        while i != 0:
            i -= 1
            num = self.num_check(num)
            if num == 1:
                return True

        return False 
    
                         





        