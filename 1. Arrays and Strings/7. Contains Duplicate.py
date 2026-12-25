
# ============================================================
# Problem: Contains Duplicate
# Topic: Arrays and Strings
# Approach: Hash Set
# ============================================================

# Description:
# Given an integer array nums, return True if any value
# appears at least twice in the array.
#
# Return False if every element is distinct.
#
# Example:
# Input:
# nums = [1, 2, 3, 1]
#
# Output:
# True
#
# Explanation:
# The number 1 appears twice in the array.
# Therefore, the array contains a duplicate.
#
# ============================================================
# Approach: Hash Set
#
# Step 1: Create an empty set called seen.
#
# Step 2: Traverse the array one element at a time.
#
# Step 3: Check whether the current number exists in seen.
#
# Step 4: If it exists, return True because a duplicate
#         has been found.
#
# Step 5: Otherwise, add the number to seen.
#
# Step 6: If the loop completes without finding duplicates,
#         return False.
#
# ============================================================

def containsDuplicate(nums):
    seen = set()

    for num in nums:

        # Check whether the number already exists
        if num in seen:
            return True

        # Store the number in the set
        seen.add(num)

    return False


# -------------------- Test Case --------------------
nums = [1, 2, 3, 1]

result = containsDuplicate(nums)

print("Input:", nums)
print("Output:", result)

# Output:
# Input: [1, 2, 3, 1]
# Output: True

# ============================================================
# Complexity Analysis
# ============================================================
# Time Complexity: O(n) - Each element is checked once.
# Space Complexity: O(n) - Set stores unique elements.
# ============================================================
