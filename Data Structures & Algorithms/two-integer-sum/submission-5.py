class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, e in enumerate(nums):
            complement = target - e

            if complement in seen:
                return [seen[complement], i]
            
            seen[e] = i
        
