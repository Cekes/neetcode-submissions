class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        temp_stack = []
        idx_stack = []

        for i, temp in enumerate(temperatures):
            while len(temp_stack) > 0 and temp > temp_stack[-1]:
                temp_stack.pop()
                idx = idx_stack.pop()
                result[idx] = i - idx
            
            temp_stack.append(temp)
            idx_stack.append(i)
                
            

        return result

