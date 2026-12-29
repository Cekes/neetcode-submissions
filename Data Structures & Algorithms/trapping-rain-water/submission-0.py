class Solution:
    def trap(self, height: List[int]) -> int:
        left_idx, right_idx = 0, len(height) - 1
        left_height, right_height = 0, 0

        trapped_volume = 0
        curr_height = 0

        prev_adj = ''
        
        while left_idx < right_idx:
            left_height, right_height = height[left_idx], height[right_idx]
            
            if prev_adj == 'left':
                trapped_volume += max(0, curr_height - left_height) 
            else:
                trapped_volume += max(0, curr_height - right_height)

            min_height = min(left_height, right_height)
            curr_height = max(curr_height, min_height)

            if left_height < right_height:
                left_idx += 1
                prev_adj = 'left'
            else:
                right_idx -= 1
                prev_adj = 'right'
            
        return trapped_volume