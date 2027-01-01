class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        up, down = 0, len(matrix) - 1
        row = []

        while up <= down:
            mid = (up + down) // 2
            value_range = matrix[mid]
            
            if value_range[0] <= target and value_range[-1] >= target:
                row = value_range
            
            if value_range[-1] < target:
                up = mid + 1
            else:
                down = mid - 1

        left, right = 0, len(row) - 1
        
        while left <= right:
            mid = (left + right) // 2
            value = row[mid]

            if value == target:
                return True
            
            if value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False
        
        
