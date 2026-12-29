class Solution:
    def trap(self, height: List[int]) -> int:
        left_idx, right_idx = 0, len(height) - 1

        trapped_volume = 0
        curr_height = 0

        while left_idx < right_idx:
            left_height, right_height = height[left_idx], height[right_idx]

            if left_height < right_height:
                min_height = left_height
                left_idx += 1
            else:
                min_height = right_height
                right_idx -= 1

            if min_height > curr_height:
                curr_height = min_height
            else:
                trapped_volume += curr_height - min_height

        return trapped_volume