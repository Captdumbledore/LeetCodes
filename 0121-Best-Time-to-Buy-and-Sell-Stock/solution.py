class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minprice = float('inf')
        maxprofit = 0

        for i in range(len(prices)):
            minprice = min(prices[i],minprice)
            maxprofit = max(maxprofit,abs(minprice-prices[i]))


        return maxprofit    
        