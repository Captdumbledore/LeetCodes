class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minprice = maxprof = prices[0]

        for price in prices:
            minprice = min(price,minprice)
            maxprof = max(maxprof,price - minprice)
            

        return maxprof       

        