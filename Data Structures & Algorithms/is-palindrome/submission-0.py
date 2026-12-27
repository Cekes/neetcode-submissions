class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join([c.lower() for c in s if c.isalnum()])
        len_s = len(s)

        for i in range(len_s // 2):
            if s[i] != s[len_s - 1 - i]:
                return False

        return True