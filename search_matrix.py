class Solution(object):
        
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        #when log mentioned means we use BS
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0])
        l, r = 0, m - 1

        # Binary search on rows
        while l <= r:
            midRow = (l + r) // 2

            if matrix[midRow][0] <= target <= matrix[midRow][n - 1]:
                # Binary search within the row
                start, end = 0, n - 1
                while start <= end:
                    mid = (start + end) // 2
                    if matrix[midRow][mid] == target:
                        return True
                    elif matrix[midRow][mid] < target:
                        start = mid + 1
                    else:
                        end = mid - 1
                return False

            elif target > matrix[midRow][n - 1]:
                l = midRow + 1
            else:
                r = midRow - 1

        return False
        
if __name__ == "__main__":
    sample_matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60]
    ]
    target_value = 3
    solution = Solution()
    found = solution.searchMatrix(sample_matrix, target_value)
    print("Target Found:", found)