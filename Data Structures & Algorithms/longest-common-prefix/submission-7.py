class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 0
        res = ""
        if not strs:
            return res
        while i < len(strs[0]):
            curr = strs[0][i]
            j = 1
            while j < len(strs):
                if i >= len(strs[j]):
                    return res
                if curr != strs[j][i]:
                    return res
                j += 1
            res += curr
            i += 1
        return res