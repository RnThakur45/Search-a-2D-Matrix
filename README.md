Search a 2D Matrix (Binary Search)
📌 Overview

This project implements an efficient solution to search for a target value in a 2D matrix where:

Each row is sorted in ascending order

The first integer of each row is greater than the last integer of the previous row

The algorithm uses binary search twice:

To find the correct row

To search within that row

This guarantees optimal performance.

🧠 Problem Description

Given a 2D matrix matrix and an integer target, return True if target exists in the matrix, otherwise return False.

Example

Input:

matrix = [
  [1, 3, 5, 7],
  [10, 11, 16, 20],
  [23, 30, 34, 60]
]
target = 3


Output:

True

🚀 Approach
Step 1: Binary Search on Rows

Use binary search to find a row where:

matrix[row][0] <= target <= matrix[row][n - 1]

Step 2: Binary Search in the Selected Row

Once the correct row is found, perform binary search on that row

This avoids scanning the entire matrix.