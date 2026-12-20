class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 1
        if not s:
            return 0
        seen = {s[0]: 0} # letter - idx
        res = 1

        while right < len(s):
            if s[right] in seen and seen[s[right]] >= left:
                left = seen[s[right]] + 1
            seen[s[right]] = right
            right += 1
            res = max(res, right - left)
        
        return res