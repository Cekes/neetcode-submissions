class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()
        nums = sorted(nums)

        def twoSum(numbers, i, j, target):
            triplets = []

            while i != j:
                num_i = numbers[i]
                num_j = numbers[j]
                sum = num_i + num_j
                if sum == -target:
                    triplets.append(sorted([num_i, num_j, target]))
                
                if sum < -target:
                    i += 1
                else:
                    j -= 1
                
            return triplets

        for k, fixed in enumerate(nums[:-1]):
            i = k + 1
            j = len(nums) - 1
            
            curr_triplets = twoSum(nums, i, j, fixed)
            for trip in curr_triplets:
                result.add(tuple(trip))
        
        return list(result)


                


        