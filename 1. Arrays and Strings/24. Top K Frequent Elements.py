"""
Problem: Top K Frequent Elements
Topic: Arrays / Hash Map / Sorting
LeetCode: 347

Problem Description:
Given an integer array nums and an integer k, return the k most frequent
elements.

You may return the answer in any order.

Example 1:
Input:
nums = [1, 1, 1, 2, 2, 3]
k = 2

Output:
[1, 2]

Explanation:
1 appears 3 times.
2 appears 2 times.
3 appears 1 time.

The 2 most frequent elements are 1 and 2.

Example 2:
Input:
nums = [1]
k = 1

Output:
[1]

Approach: Hash Map + Sorting

1. Create a dictionary to store the frequency of each number.
2. Traverse the array and count occurrences using get().
3. Sort the unique numbers based on their frequency in descending order.
4. Return the first k elements from the sorted list.

"""


def topKFrequent(nums, k):
    frequency = {}

    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    sorted_nums = sorted(
        frequency,
        key=frequency.get,
        reverse=True
    )

    return sorted_nums[:k]


# Test Case 1
nums = [1, 1, 1, 2, 2, 3]
k = 2
print(topKFrequent(nums, k))  # Output: [1, 2]

# Test Case 2
nums = [1]
k = 1
print(topKFrequent(nums, k))  # Output: [1]

# Test Case 3
nums = [4, 4, 4, 5, 5, 6]
k = 1
print(topKFrequent(nums, k))  # Output: [4]

# Test Case 4
nums = [1, 2, 2, 3, 3, 3]
k = 2
print(topKFrequent(nums, k))  # Output: [3, 2]


"""
Time Complexity: O(n + m log m)
    n = total number of elements
    m = number of unique elements

    Frequency counting takes O(n).
    Sorting the unique elements takes O(m log m).

Space Complexity: O(m)
    The frequency dictionary and sorted unique elements
    require additional space proportional to the unique elements.
"""
