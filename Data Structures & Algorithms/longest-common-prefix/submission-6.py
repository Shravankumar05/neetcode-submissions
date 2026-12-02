class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 0
        res = ""
        while i < len(strs[0]):
            curr = strs[0][i]
            j = 0
            while j < len(strs):
                if i >= len(strs[j]):
                    return res
                if strs[j][i] != curr:
                    return res
                j += 1
            res += curr
            i += 1
        return res