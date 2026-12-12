class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c for c in s if 'A' <= c <= 'Z' or 'a' <= c <= 'z' or '0' <= c <= '9').lower()
        i = 0
        j = len(s) - 1
        while i < j:

            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                return False
        return True
        