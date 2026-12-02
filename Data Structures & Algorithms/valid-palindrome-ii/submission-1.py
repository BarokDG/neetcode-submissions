class Solution:
    def isPalindrome(self, left: int, right: int, s: str) -> bool:
        while left < right:
            if s[left] != s[right]:
                return False
            
            left += 1
            right -= 1
        
        return True

    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
                continue
            
            return self.isPalindrome(l + 1, r, s) or self.isPalindrome(l, r - 1, s)
            
        return True
