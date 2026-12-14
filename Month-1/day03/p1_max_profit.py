def max_profit(prices):
    lowest = prices[0]
    best = 0
    for price in prices:
        if price < lowest:
            lowest = price
        profit = price - lowest
        if profit > best:
            best = profit
    return best


print(max_profit([7, 1, 5, 3, 6, 4]))   # 5
print(max_profit([7, 6, 4, 3, 1]))      # 0
print(max_profit([5]))                  # 0
