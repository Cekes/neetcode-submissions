class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}

        for s in strs:
            key = tuple(sorted(s))

            if key not in ana_dict:
                ana_dict[key] = []

            ana_dict[key].append(s)

        return list(ana_dict.values())


        