# Q3. Write a program to solve a fractional knapsack problem using a greedy method. 

# INPUT:---
# Program to solve Fractional Knapsack Problem
# using Greedy Method

# Function to solve Fractional Knapsack
def fractional_knapsack(weights, profits, capacity, n):

    # Calculate profit/weight ratio
    items = []

    for i in range(n):
        ratio = profits[i] / weights[i]
        items.append((ratio, weights[i], profits[i], i + 1))

    # Sort items according to profit/weight ratio
    items.sort(reverse=True)

    total_profit = 0
    remaining_capacity = capacity

    print("\nItems selected:")
    print("Item\tWeight\tProfit\tRatio\tFraction")

    for ratio, weight, profit, item_no in items:

        if remaining_capacity == 0:
            break

        # If complete item can be added
        if weight <= remaining_capacity:
            fraction = 1
            total_profit += profit
            remaining_capacity -= weight

        # If only a fraction can be added
        else:
            fraction = remaining_capacity / weight
            total_profit += profit * fraction
            remaining_capacity = 0

        print(item_no, "\t", weight, "\t", profit,
              "\t", round(ratio, 2), "\t", round(fraction, 2))

    print("\nMaximum Profit =", round(total_profit, 2))


# Main Program
print("FRACTIONAL KNAPSACK USING GREEDY METHOD")
print("----------------------------------------")

n = int(input("Enter number of items: "))

weights = []
profits = []

print("\nEnter weights of items:")
for i in range(n):
    weight = float(input("Weight of item " + str(i + 1) + ": "))
    weights.append(weight)

print("\nEnter profits of items:")
for i in range(n):
    profit = float(input("Profit of item " + str(i + 1) + ": "))
    profits.append(profit)

capacity = float(input("\nEnter capacity of knapsack: "))

fractional_knapsack(weights, profits, capacity, n)




# OUTPUT:--
# FRACTIONAL KNAPSACK USING GREEDY METHOD
# ----------------------------------------
# Enter number of items: 3

# Enter weights of items:
# Weight of item 1: 10
# Weight of item 2: 20
# Weight of item 3: 30

# Enter profits of items:
# Profit of item 1: 60
# Profit of item 2: 100
# Profit of item 3: 120

# Enter capacity of knapsack: 50
# Items selected:
# Item    Weight    Profit    Ratio    Fraction
# 1       10        60        6.0      1
# 2       20        100       5.0      1
# 3       30        120       4.0      0.67

# Maximum Profit = 240.0
# Complexity
# Time Complexity: O(n log n)
# Space Complexity: O(n)



# Complexity Analysis

# 1. Time Complexity - O(n log n)
# 2. Space Complexity - O(n)