class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        print(num_set)
        sequence_start = []

        longest_sequence = 0

        for num in num_set:
            if num - 1 in num_set:
                continue
            
            curr_num = num
            curr_sequence = 0
            flag = True
            while flag:
                curr_num += 1
                curr_sequence += 1
                flag = curr_num in num_set
            
            if curr_sequence > longest_sequence:
                longest_sequence = curr_sequence
            
            
        
        return longest_sequence
                
