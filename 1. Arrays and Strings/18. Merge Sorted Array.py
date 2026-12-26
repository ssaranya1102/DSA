
# ============================================================
# Problem: Merge Sorted Array
# Topic: Arrays and Strings
# Problem Number: LeetCode 88
# ============================================================

# Description:
# Given two sorted integer arrays nums1 and nums2,
# merge nums2 into nums1 as one sorted array.
#
# nums1 has a length of m + n, where:
# - The first m elements contain valid values.
# - The remaining n elements are initialized to zero.
#
# nums2 contains n valid elements.
#
# The merged array must be stored inside nums1.
#
# Example:
# Input:
# nums1 = [1, 2, 3, 0, 0, 0]
# m = 3
# nums2 = [2, 5, 6]
# n = 3
#
# Output:
# [1, 2, 2, 3, 5, 6]
#
# ============================================================
# SOLUTION 1: Concatenation and Sorting
# Approach: Combine and Sort
#
# Step 1: Take the first m valid elements from nums1.
#
# Step 2: Take the first n valid elements from nums2.
#
# Step 3: Combine both arrays.
#
# Step 4: Store the combined elements inside nums1.
#
# Step 5: Sort nums1 in ascending order.
#
# ============================================================

def merge_solution1(nums1, m, nums2, n):
    nums1[:] = nums1[:m] + nums2[:n]
    nums1.sort()
    return nums1


# ============================================================
# SOLUTION 2: Three Pointers
# Approach: Merge from the End (Optimal)
#
# Step 1: Initialize pointer i at the last valid element
#         of nums1.
#
# Step 2: Initialize pointer j at the last element of nums2.
#
# Step 3: Initialize pointer k at the last position of nums1.
#
# Step 4: Compare nums1[i] and nums2[j].
#
# Step 5: Place the larger element at nums1[k].
#
# Step 6: Move the corresponding pointer backward.
#
# Step 7: Continue until all elements of nums2 are merged.
#
# Why merge from the end?
# nums1 has empty positions at the end, so we can place
# larger elements there without overwriting valid values.
#
# ============================================================

def merge_solution2(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    k = m + n - 1

    # Merge elements from the end
    while j >= 0:

        # If nums1 has a larger element, place it at the end
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1

        # Otherwise, place the element from nums2
        else:
            nums1[k] = nums2[j]
            j -= 1

        k -= 1

    return nums1


# ============================================================
# TEST CASES
# ============================================================

# -------------------- Solution 1 --------------------
nums1 = [1, 2, 3, 0, 0, 0]
m = 3

nums2 = [2, 5, 6]
n = 3

result = merge_solution1(nums1, m, nums2, n)

print("Solution 1: Concatenation and Sorting")
print("Output:", result)

# Output:
# [1, 2, 2, 3, 5, 6]


# -------------------- Solution 2 --------------------
nums1 = [1, 2, 3, 0, 0, 0]
m = 3

nums2 = [2, 5, 6]
n = 3

result = merge_solution2(nums1, m, nums2, n)

print("Solution 2: Three Pointers")
print("Output:", result)

# Output:
# [1, 2, 2, 3, 5, 6]


# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================

# Solution 1: Concatenation and Sorting
# Time Complexity: O((m + n) log(m + n))
# Space Complexity: O(m + n)
# Extra list is created during concatenation.
#
# Solution 2: Three Pointers
# Time Complexity: O(m + n)
# Space Complexity: O(1) auxiliary space
# The merge is performed directly inside nums1.
#
# ============================================================
