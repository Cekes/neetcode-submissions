class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()
        nums = sorted(nums)
        prev_fixed = 0

        for k, fixed in enumerate(nums[:-2]):
            if k != 0 and fixed == prev_fixed:
                continue
            
            if fixed > 0:
                break

            i = k + 1
            j = len(nums) - 1

            while i < j:
                sum = nums[i] + nums[j]
                if sum == -fixed:
                    result.add(tuple([fixed, nums[i], nums[j]]))
                    i += 1
                    j -= 1
                elif sum < -fixed:
                    i += 1
                else:
                    j -= 1
            
            prev_fixed = fixed

        
        return list(result)


                


        