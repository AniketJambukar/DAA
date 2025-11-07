# Fractional Knapsack using Greedy Method

items = [(60, 10), (100, 20), (120, 30)]  # (profit, weight)
capacity = 50

# Calculate profit/weight ratio
items = sorted(items, key=lambda x: x[0]/x[1], reverse=True)

total_profit = 0

for profit, weight in items:
    if capacity >= weight:
        total_profit += profit
        capacity -= weight
    else:
        total_profit += (profit/weight) * capacity
        break

print("Maximum Profit:", total_profit)
