class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        idx_stack = []

        for i, temp in enumerate(temperatures):
            while len(idx_stack) > 0 and temp > temperatures[idx_stack[-1]]:
                idx = idx_stack.pop()
                result[idx] = i - idx
            
            idx_stack.append(i)
                
            

        return result

