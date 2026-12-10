class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minprice = float('inf')
        maxprof = 0

        for price in prices:
                minprice = min(minprice,price)
                maxprof = max(maxprof,price-minprice)  

        return maxprof         