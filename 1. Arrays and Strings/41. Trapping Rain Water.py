"""
Problem: Trapping Rain Water
Topic: Arrays / Two Pointers
LeetCode: 42

https://chatgpt.com/s/i_6b377dc7217c81919b721bdc6416c884

Problem Description:
Given n non-negative integers representing an elevation map where the
width of each bar is 1, calculate how much water can be trapped
after raining.

Example 1:
Input:
height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

Output:
6

Explanation:
The elevation map can trap 6 units of rainwater.

Example 2:
Input:
height = [4, 2, 0, 3, 2, 5]

Output:
9

Approach 1: Brute Force

1. Initialize water to zero.
2. Traverse every position in the elevation array.
3. Find the maximum height to the left of the current position.
4. Find the maximum height to the right of the current position.
5. Calculate trapped water:

   current_water = min(max_left, max_right) - height[i]

6. Add current_water to the total water.
7. Return the total trapped water.

Why does this work?

Water at any position depends on the shorter boundary:
- Maximum height on the left.
- Maximum height on the right.

The water level is determined by the minimum of these two heights.

"""


def trap(height):
    n = len(height)
    water = 0

    for i in range(n):
        max_left = max(height[:i + 1])
        max_right = max(height[i:])

        current_water = min(max_left, max_right) - height[i]

        water += current_water

    return water


# Test Case 1
height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
print(trap(height))  # Output: 6

# Test Case 2
height = [4, 2, 0, 3, 2, 5]
print(trap(height))  # Output: 9

# Test Case 3
height = [1, 0, 1]
print(trap(height))  # Output: 1

# Test Case 4
height = [3, 0, 2, 0, 4]
print(trap(height))  # Output: 7

# Test Case 5
height = [1, 2, 3, 4, 5]
print(trap(height))  # Output: 0


"""
Time Complexity: O(n^2)
    For every index:
    - max(height[:i + 1]) takes O(n) in the worst case.
    - max(height[i:]) takes O(n) in the worst case.
    Overall, the algorithm takes O(n^2).

Space Complexity: O(n)
    Slicing creates temporary lists of up to O(n) elements.
    These temporary lists are created and discarded during traversal.
"""
