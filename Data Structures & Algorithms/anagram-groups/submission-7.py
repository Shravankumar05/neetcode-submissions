class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        x = {}

        for i, word in enumerate(strs):
            sorted_word = ''.join(sorted(word))
            if sorted_word in x:
                x[sorted_word].append(i)
            else:
                x[sorted_word] = [i]
        
        res = []

        for key, values in x.items():
            curr = [strs[value] for value in values]
            res.append(curr)
        
        return res