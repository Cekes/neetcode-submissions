class Solution:
    def isValid(self, s: str) -> bool:
        """
        :type s: str
        :rtype: bool
        """

        paran_dict = {'(': ')', '{': '}', '[': ']'}

        stack = []

        for ch in s:
            if ch in "({[":
                stack.append(paran_dict[ch])
            else:
                if len(stack) == 0 or ch != stack.pop():
                    return False
        
        return len(stack) == 0