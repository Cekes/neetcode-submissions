class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []
        
        for i, height in enumerate(heights):
            start = i

            while stack and stack[-1][1] > height:
                current_start, current_height = stack.pop()
                
                current_area = (i - current_start) * current_height
                
                if current_area > max_area:
                    max_area = current_area
                
                start = current_start
            
            stack.append((start, height))

        for i, height in stack:
            area = (len(heights) - i) * height
            if area > max_area:
                max_area = area
        
        return max_area
