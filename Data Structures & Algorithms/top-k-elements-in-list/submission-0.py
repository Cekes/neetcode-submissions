class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = Counter(nums)
        common = cnt.most_common(k)
        
        return [i for (i, _) in common]
        