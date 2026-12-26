
# ============================================================
# Problem: Best Time to Buy and Sell Stock
# Topic: Arrays
# Approach: Greedy
# ============================================================

# Description:
# Given an array prices where prices[i] represents the
# stock price on the i-th day, find the maximum profit
# that can be achieved by buying and selling the stock.
#
# You must buy before you sell.
#
# You can complete at most one transaction.
#
# Return 0 if no profit is possible.
#
# Example:
# Input:
# prices = [7, 1, 5, 3, 6, 4]
#
# Output:
# 5
#
# Explanation:
# Buy the stock at price 1 and sell it at price 6.
# Maximum Profit = 6 - 1 = 5.
#
# ============================================================
# Approach: Greedy
#
# Step 1: Initialize buy with the first stock price.
#
# Step 2: Initialize max_profit to 0.
#
# Step 3: Traverse the prices starting from the second day.
#
# Step 4: Calculate profit using the current price minus
#         the minimum buying price seen so far.
#
# Step 5: Update max_profit if the current profit is higher.
#
# Step 6: Update buy with the minimum price seen so far.
#
# Step 7: Return max_profit after completing the loop.
#
# ============================================================

def maxProfit(prices):
    buy = prices[0]
    max_profit = 0

    for price in prices[1:]:

        # Calculate profit using the current selling price
        profit = price - buy

        # Update maximum profit
        max_profit = max(max_profit, profit)

        # Update minimum buying price
        buy = min(buy, price)

    return max_profit


# -------------------- Test Case --------------------
prices = [7, 1, 5, 3, 6, 4]

result = maxProfit(prices)

print("Input:", prices)
print("Output:", result)

# Output:
# Input: [7, 1, 5, 3, 6, 4]
# Output: 5

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Each price is checked once.
# Space Complexity: O(1) - Only a few variables are used.
# ============================================================
