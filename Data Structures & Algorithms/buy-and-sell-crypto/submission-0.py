class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low=prices[0]
        result=0
        for i in prices:
            if i<low:
                low=i
            profit=i-low
            if profit>result:
                result=profit
        return result