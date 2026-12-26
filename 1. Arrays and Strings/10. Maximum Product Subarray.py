
# ============================================================
# Problem: Maximum Product Subarray
# Topic: Arrays
# Approach: Dynamic Programming
# ============================================================

# Description:
# Given an integer array nums, find a subarray that has
# the largest product and return that product.
#
# A subarray is a contiguous part of an array.
#
# Example:
# Input:
# nums = [2, 3, -2, 4]
#
# Output:
# 6
#
# Explanation:
# The subarray [2, 3] has the largest product.
#
# Maximum Product = 2 * 3 = 6.
#
# ============================================================
# Approach: Dynamic Programming
#
# Step 1: Initialize max_product with the first element.
#
# Step 2: Initialize min_product with the first element.
#
# Step 3: Initialize result with the first element.
#
# Step 4: Traverse the array starting from the second element.
#
# Step 5: If the current number is negative, swap
#         max_product and min_product.
#
# Step 6: Calculate the maximum product by choosing
#         the current number or extending the previous
#         maximum product.
#
# Step 7: Calculate the minimum product by choosing
#         the current number or extending the previous
#         minimum product.
#
# Step 8: Update result if max_product is greater.
#
# Step 9: Return result after completing the loop.
#
# ============================================================

def maxProduct(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]

    for num in nums[1:]:

        # Swap maximum and minimum when current number is negative
        if num < 0:
            max_product, min_product = min_product, max_product

        # Update maximum product ending at current position
        max_product = max(num, max_product * num)

        # Update minimum product ending at current position
        min_product = min(num, min_product * num)

        # Update overall maximum product
        result = max(result, max_product)

    return result


# -------------------- Test Case --------------------
nums = [2, 3, -2, 4]

result = maxProduct(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [2, 3, -2, 4]
# Output: 6

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Each element is checked once.
# Space Complexity: O(1) - Only a few variables are used.
# ============================================================
