#https://chatgpt.com/s/i_6b302f0efa088191865de08236fbe94c

# ============================================================
# Problem: Container With Most Water
# Topic: Arrays and Strings
# Approach: Two Pointers (Greedy)
# Problem Number: LeetCode 11
# ============================================================

# Description:
# Given an integer array height of length n,
# n vertical lines are drawn at positions i and height[i].
#
# Find two lines that together with the x-axis form a container
# that holds the maximum amount of water.
#
# Return the maximum water area.
#
# Example:
# Input:
# height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
#
# Output:
# 49
#
# Explanation:
# Choose the lines at index 1 and index 8.
#
# Width = 8 - 1 = 7
# Height = min(8, 7) = 7
#
# Area = Width * Height
#      = 7 * 7
#      = 49
#
# ============================================================
# Approach: Two Pointers
#
# Step 1: Initialize left pointer at the beginning.
#
# Step 2: Initialize right pointer at the end.
#
# Step 3: Calculate the width between the two pointers.
#
# Step 4: Calculate the water height using the smaller
#         of the two boundary heights.
#
# Step 5: Calculate the area:
#         area = width * water_height
#
# Step 6: Update max_area if the current area is larger.
#
# Step 7: Move the pointer pointing to the shorter line.
#         This may help find a taller boundary.
#
# Step 8: Repeat until left and right meet.
#
# Step 9: Return max_area.
#
# ============================================================

def maxArea(height):
    left = 0
    right = len(height) - 1
    max_area = 0

    while left < right:

        # Calculate width between the two lines
        width = right - left

        # Water height is limited by the shorter line
        water_height = min(height[left], height[right])

        # Calculate the current container area
        area = width * water_height

        # Update maximum area
        max_area = max(max_area, area)

        # Move the pointer at the shorter boundary
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_area


# -------------------- Test Case 1 --------------------
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

result = maxArea(height)

print("Input:", height)
print("Output:", result)

# Output:
# Input: [1, 8, 6, 2, 5, 4, 8, 3, 7]
# Output: 49


# -------------------- Test Case 2 --------------------
height = [1, 1]

result = maxArea(height)

print("Input:", height)
print("Output:", result)

# Output:
# Input: [1, 1]
# Output: 1


# -------------------- Test Case 3 --------------------
height = [4, 3, 2, 1, 4]

result = maxArea(height)

print("Input:", height)
print("Output:", result)

# Output:
# Input: [4, 3, 2, 1, 4]
# Output: 16


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Each pointer moves inward at most n times in total.
#
# Space Complexity: O(1)
# Only a fixed number of variables are used.
# ============================================================
