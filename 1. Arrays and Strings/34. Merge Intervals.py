"""
Problem: Merge Intervals
Topic: Arrays / Sorting
LeetCode: 56

Problem Description:
Given an array of intervals where intervals[i] = [start, end],
merge all overlapping intervals and return an array of the non-overlapping
intervals that cover all the intervals in the input.

Example 1:
Input:
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]

Output:
[[1, 6], [8, 10], [15, 18]]

Explanation:
Intervals [1, 3] and [2, 6] overlap, so they merge into [1, 6].

Example 2:
Input:
intervals = [[1, 4], [4, 5]]

Output:
[[1, 5]]

Explanation:
Intervals that touch at an endpoint are considered overlapping.

Approach: Sorting + Greedy

1. Sort intervals by their starting value.
2. Initialize merged with the first interval.
3. Traverse the remaining intervals.
4. Get the last interval in merged.
5. If the current interval starts before or at the last interval's end:
   - Merge them.
   - Update the last interval's end to the maximum end value.
6. Otherwise, append the current interval to merged.
7. Return merged.

"""


def merge(intervals):
    intervals.sort()

    merged = [intervals[0]]

    for current in intervals[1:]:
        last = merged[-1]

        if current[0] <= last[1]:
            last[1] = max(last[1], current[1])
        else:
            merged.append(current)

    return merged


# Test Case 1
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(merge(intervals))
# Output: [[1, 6], [8, 10], [15, 18]]

# Test Case 2
intervals = [[1, 4], [4, 5]]
print(merge(intervals))
# Output: [[1, 5]]

# Test Case 3
intervals = [[1, 4], [2, 3]]
print(merge(intervals))
# Output: [[1, 4]]

# Test Case 4
intervals = [[1, 2], [3, 4], [5, 6]]
print(merge(intervals))
# Output: [[1, 2], [3, 4], [5, 6]]

# Test Case 5
intervals = [[1, 10], [2, 3], [4, 5], [6, 7]]
print(merge(intervals))
# Output: [[1, 10]]


"""
Time Complexity: O(n log n)
    Sorting intervals takes O(n log n).
    Traversing the intervals takes O(n).

Space Complexity:
    O(n) for the merged output in the worst case.
    Sorting may also require additional memory.

Note:
    This solution assumes intervals is non-empty.
    The sort and merge operations modify the original interval lists.
"""
