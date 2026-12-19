class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        while left < right:
            if s[left] != s[right]:
                # skip left and check - s[left+1:right+1] == s[left+1:right+1][::-1]
                # skip right and check - s[left:right] == s[left:right][::-1]
                return s[left+1:right+1] == s[left+1:right+1][::-1] or s[left:right] == s[left:right][::-1]
            
            left += 1
            right -= 1
        
        return True