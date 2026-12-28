class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_idx = 0
        right_idx = len(heights) - 1

        left_height = 0
        right_height = 0
        max_water = 0

        while left_idx <= right_idx:
            left_height = heights[left_idx]
            right_height = heights[right_idx]
            min_height = min(left_height, right_height)
            volume = (right_idx - left_idx) * min_height

            if volume > max_water:
                max_water = volume

            if left_height == min_height:
                left_idx += 1
            else:
                right_idx -= 1

        return max_water
