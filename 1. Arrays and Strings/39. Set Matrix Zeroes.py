"""
Problem: Set Matrix Zeroes
Topic: Arrays / Matrix
LeetCode: 73

Problem Description:
Given an m x n integer matrix, if an element is 0, set its entire row
and column to 0.

You must do it in-place.

Example 1:
Input:
matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

Output:
[
    [1, 0, 1],
    [0, 0, 0],
    [1, 0, 1]
]

Explanation:
The element at position (1, 1) is zero.
Therefore, row 1 and column 1 become zero.

Example 2:
Input:
matrix = [
    [0, 1, 2, 0],
    [3, 4, 5, 2],
    [1, 3, 1, 5]
]

Output:
[
    [0, 0, 0, 0],
    [0, 4, 5, 0],
    [0, 3, 1, 0]
]

Approach: Row and Column Tracking

1. Calculate the number of rows and columns.
2. Create two Boolean arrays:
   - rows to track which rows contain zero.
   - cols to track which columns contain zero.
3. Traverse the entire matrix.
4. Whenever a zero is found:
   - Mark its row as True.
   - Mark its column as True.
5. Traverse the matrix again.
6. If the current row or column is marked True, set the element to zero.
7. Return the modified matrix.

"""


def setZeroes(matrix):
    m = len(matrix)
    n = len(matrix[0])

    rows = [False] * m
    cols = [False] * n

    # Step 1: Find all zero positions
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                rows[i] = True
                cols[j] = True

    # Step 2: Set rows and columns to zero
    for i in range(m):
        for j in range(n):
            if rows[i] or cols[j]:
                matrix[i][j] = 0

    return matrix


# Test Case 1
matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

setZeroes(matrix)

for row in matrix:
    print(row)

# Output:
# [1, 0, 1]
# [0, 0, 0]
# [1, 0, 1]


# Test Case 2
matrix = [
    [0, 1, 2, 0],
    [3, 4, 5, 2],
    [1, 3, 1, 5]
]

setZeroes(matrix)

for row in matrix:
    print(row)

# Output:
# [0, 0, 0, 0]
# [0, 4, 5, 0]
# [0, 3, 1, 0]


# Test Case 3
matrix = [[1, 2], [3, 4]]
setZeroes(matrix)
print(matrix)
# Output: [[1, 2], [3, 4]]


# Test Case 4
matrix = [[0, 1], [1, 1]]
setZeroes(matrix)
print(matrix)
# Output: [[0, 0], [0, 1]]


# Test Case 5
matrix = [[1], [0], [3]]
setZeroes(matrix)
print(matrix)
# Output: [[1], [0], [3]]


"""
Time Complexity: O(m * n)
    First traversal checks every matrix element.
    Second traversal updates every matrix element.

Space Complexity: O(m + n)
    rows array requires O(m) space.
    cols array requires O(n) space.
"""
