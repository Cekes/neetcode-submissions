class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_count = 0

        for num in nums:
            if num != 0:
                product *= num
            else:
                zero_count += 1

        if zero_count >= 2:
            return [0] * len(nums)
        
        if zero_count == 0:
            return [int(product / num) for num in nums]
        
        return [0 if num != 0 else product for num in nums]
        
        

        