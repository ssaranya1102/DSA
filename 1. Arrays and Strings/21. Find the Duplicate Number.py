
# ============================================================
# Problem: Find the Duplicate Number
# Topic: Arrays and Strings
# Approach: Floyd's Cycle Detection Algorithm
# Problem Number: LeetCode 287
# ============================================================

# Description:
# Given an array nums containing n + 1 integers where each
# integer is in the range [1, n] inclusive,
# find the duplicate number.
#
# There is only one repeated number, but it may appear
# more than once.
#
# The solution must:
# - Not modify the input array.
# - Use only constant extra space.
#
# Example:
# Input:
# nums = [1, 3, 4, 2, 2]
#
# Output:
# 2
#
# Explanation:
# The number 2 appears more than once.
#
# ============================================================
# Approach: Floyd's Cycle Detection Algorithm
#
# Step 1: Treat each array value as the next pointer.
#         Example: index 1 points to index nums[1].
#
# Step 2: Initialize slow and fast pointers at nums[0].
#
# Step 3: Move slow by one step:
#         slow = nums[slow]
#
# Step 4: Move fast by two steps:
#         fast = nums[nums[fast]]
#
# Step 5: Continue until slow and fast meet.
#         This indicates a cycle.
#
# Step 6: Reset slow to nums[0].
#
# Step 7: Move both pointers one step at a time.
#
# Step 8: The point where they meet again is the duplicate.
#
# ============================================================

def findDuplicate(nums):
    slow = nums[0]
    fast = nums[0]

    # Phase 1: Detect the cycle
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]

        if slow == fast:
            break

    # Phase 2: Find the cycle entrance
    slow = nums[0]

    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

    return slow


# -------------------- Test Case 1 --------------------
nums = [1, 3, 4, 2, 2]

result = findDuplicate(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [1, 3, 4, 2, 2]
# Output: 2


# -------------------- Test Case 2 --------------------
nums = [3, 1, 3, 4, 2]

result = findDuplicate(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [3, 1, 3, 4, 2]
# Output: 3


# -------------------- Test Case 3 --------------------
nums = [1, 1]

result = findDuplicate(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [1, 1]
# Output: 1


# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n)
# Floyd's cycle detection traverses the sequence linearly.
#
# Space Complexity: O(1)
# Only two pointers are used.
# The input array is not modified.
# ============================================================
