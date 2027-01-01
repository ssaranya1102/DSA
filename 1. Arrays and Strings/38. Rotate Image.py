"""
Problem: Rotate Image
Topic: Arrays / Matrix
LeetCode: 48

Problem Description:
You are given an n x n 2D matrix representing an image.

Rotate the image 90 degrees clockwise.

You must rotate the image in-place, which means you have to modify
the input matrix directly.

Do not allocate another 2D matrix.

Example 1:
Input:
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

Output:
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]

Example 2:
Input:
matrix = [
    [5, 1, 9, 11],
    [2, 4, 8, 10],
    [13, 3, 6, 7],
    [15, 14, 12, 16]
]

Output:
[
    [15, 13, 2, 5],
    [14, 3, 4, 1],
    [12, 6, 8, 9],
    [16, 7, 10, 11]
]

Approach: Transpose + Reverse Rows

1. Transpose the matrix:
   - Convert rows into columns.
   - Swap matrix[i][j] with matrix[j][i].
   - Only traverse the upper triangle to avoid swapping twice.

2. Reverse each row:
   - Reverse every row using the reverse() method.

3. Return the rotated matrix.

Why does this work?
Transposing changes the matrix across its main diagonal.
Reversing each row then produces a 90-degree clockwise rotation.

"""


def rotate(matrix):
    n = len(matrix)

    # Step 1: Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for i in range(n):
        matrix[i].reverse()

    return matrix


# Test Case 1
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

rotate(matrix)

for row in matrix:
    print(row)

# Output:
# [7, 4, 1]
# [8, 5, 2]
# [9, 6, 3]


# Test Case 2
matrix = [
    [5, 1, 9, 11],
    [2, 4, 8, 10],
    [13, 3, 6, 7],
    [15, 14, 12, 16]
]

rotate(matrix)

for row in matrix:
    print(row)

# Output:
# [15, 13, 2, 5]
# [14, 3, 4, 1]
# [12, 6, 8, 9]
# [16, 7, 10, 11]


# Test Case 3
matrix = [[1]]
rotate(matrix)
print(matrix)
# Output: [[1]]


# Test Case 4
matrix = [
    [1, 2],
    [3, 4]
]

rotate(matrix)
print(matrix)
# Output: [[3, 1], [4, 2]]


"""
Time Complexity: O(n^2)
    Transposing the matrix takes O(n^2).
    Reversing all rows takes O(n^2).

Space Complexity: O(1)
    The matrix is modified in-place.
    No additional matrix is created.
"""
