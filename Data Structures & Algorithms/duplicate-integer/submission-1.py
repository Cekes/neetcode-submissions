class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_sorted = sorted(nums)

        for i in range(len(nums_sorted) - 1):
            if nums_sorted[i + 1] == nums_sorted[i]:
                return True
        
        return False
            