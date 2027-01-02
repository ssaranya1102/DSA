"""
Problem: Gas Station
Topic: Arrays / Greedy
LeetCode: 134

Problem Description:
There are n gas stations along a circular route.

At the ith gas station:
- gas[i] represents the amount of gas available.
- cost[i] represents the amount of gas required to travel
  from the ith station to the next station.

You have an unlimited gas tank capacity, but initially your tank is empty.

Return the starting gas station's index if you can travel around
the circuit once in the clockwise direction.

Otherwise, return -1.

You can only start at one gas station.

Example 1:
Input:
gas = [1, 2, 3, 4, 5]
cost = [3, 4, 5, 1, 2]

Output:
3

Explanation:
Start at station 3.

Gas collected = 4
Cost to next station = 1
Remaining gas = 3

You can complete the circular journey starting from index 3.

Example 2:
Input:
gas = [2, 3, 4]
cost = [3, 4, 3]

Output:
-1

Explanation:
The total available gas is less than the total travel cost.
Therefore, completing the circuit is impossible.

Approach: Greedy

1. Initialize:
   - total_gas = 0
   - tank = 0
   - start = 0

2. Traverse every gas station.
3. Calculate the balance:

   balance = gas[i] - cost[i]

4. Add the balance to total_gas and tank.
5. If tank becomes negative:
   - The current starting point cannot reach the next station.
   - Update start = i + 1.
   - Reset tank = 0.
6. After traversing all stations:
   - If total_gas is negative, return -1.
   - Otherwise, return start.

Why does this work?

If the tank becomes negative at station i, none of the stations
between the current start and i can be a valid starting point.

Therefore, we can safely start from i + 1.

If the total gas is greater than or equal to the total cost,
a valid starting station exists.

"""


def canCompleteCircuit(gas, cost):
    total_gas = 0
    tank = 0
    start = 0

    for i in range(len(gas)):

        balance = gas[i] - cost[i]

        total_gas += balance
        tank += balance

        if tank < 0:
            start = i + 1
            tank = 0

    if total_gas < 0:
        return -1

    return start


# Test Case 1
gas = [1, 2, 3, 4, 5]
cost = [3, 4, 5, 1, 2]
print(canCompleteCircuit(gas, cost))  # Output: 3

# Test Case 2
gas = [2, 3, 4]
cost = [3, 4, 3]
print(canCompleteCircuit(gas, cost))  # Output: -1

# Test Case 3
gas = [5]
cost = [4]
print(canCompleteCircuit(gas, cost))  # Output: 0

# Test Case 4
gas = [3, 1, 1]
cost = [1, 2, 2]
print(canCompleteCircuit(gas, cost))  # Output: 0

# Test Case 5
gas = [4, 5, 2, 6, 5, 3]
cost = [3, 2, 7, 3, 2, 9]
print(canCompleteCircuit(gas, cost))  # Output: -1


"""
Time Complexity: O(n)
    We traverse the gas and cost arrays exactly once.

Space Complexity: O(1)
    Only three variables are used.
"""
