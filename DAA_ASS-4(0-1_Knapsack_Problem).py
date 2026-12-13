# Q4. Write a program to solve a 0-1 knapsack problem using a dynamic programming or branch and bound strategy.

# INPUT:---
# Program to solve 0/1 Knapsack Problem
# using Dynamic Programming

def knapsack(weights, profits, capacity, n):

    # Create DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Build the DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):

            # If current item's weight is less than
            # or equal to current capacity
            if weights[i - 1] <= w:

                dp[i][w] = max(
                    profits[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )

            # If item cannot be included
            else:
                dp[i][w] = dp[i - 1][w]

    # Maximum profit
    max_profit = dp[n][capacity]

    # Find selected items
    w = capacity
    selected_items = []

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(i)
            w = w - weights[i - 1]

    selected_items.reverse()

    print("\nDP Table:")
    for row in dp:
        print(row)

    print("\nMaximum Profit =", max_profit)

    print("Selected Items:", end=" ")
    for item in selected_items:
        print(item, end=" ")


# Main Program
print("0-1 KNAPSACK USING DYNAMIC PROGRAMMING")
print("--------------------------------------")

n = int(input("Enter number of items: "))

weights = []
profits = []

print("\nEnter weights of items:")
for i in range(n):
    weight = int(input("Weight of item " + str(i + 1) + ": "))
    weights.append(weight)

print("\nEnter profits of items:")
for i in range(n):
    profit = int(input("Profit of item " + str(i + 1) + ": "))
    profits.append(profit)

capacity = int(input("\nEnter capacity of knapsack: "))

knapsack(weights, profits, capacity, n)





# OUTPUT:---
# 0-1 KNAPSACK USING DYNAMIC PROGRAMMING
# --------------------------------------
# Enter number of items: 4

# Enter weights of items:
# Weight of item 1: 2
# Weight of item 2: 3
# Weight of item 3: 4
# Weight of item 4: 5

# Enter profits of items:
# Profit of item 1: 3
# Profit of item 2: 4
# Profit of item 3: 5
# Profit of item 4: 6

# Enter capacity of knapsack: 5
# DP Table:
# [0, 0, 0, 0, 0, 0]
# [0, 0, 3, 3, 3, 3]
# [0, 0, 3, 4, 4, 7]
# [0, 0, 3, 4, 5, 7]
# [0, 0, 3, 4, 5, 7]

# Maximum Profit = 7
# Selected Items: 1 2



# Complexity
# 1. Time Complexity: O(n × W)
# 2. Space Complexity: O(n × W)