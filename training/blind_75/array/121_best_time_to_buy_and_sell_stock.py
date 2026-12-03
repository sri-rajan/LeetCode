def maxProfit(prices):
    """
    :type prices: List[int]
    :rtype: int
    """
    if not len(prices) or len(prices) < 2:
        return 0
    maxProfit = 0
    least = prices[0]
    for i in range(1, len(prices)):
        curr = prices[i]
        profit = prices[i] - least
        maxProfit = max(maxProfit, profit)
        least = min(least, curr)
    return maxProfit


prices = [7, 1, 5, 3, 6, 4]
answer = maxProfit(prices)
print("this si answer", answer)
