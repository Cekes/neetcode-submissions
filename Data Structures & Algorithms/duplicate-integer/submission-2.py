import numpy as np

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_sorted = sorted(nums)
        nums_sorted_1 = np.array(nums_sorted[:-1])
        nums_sorted_2 = np.array(nums_sorted[1:])

        return bool(np.any(nums_sorted_1 == nums_sorted_2))