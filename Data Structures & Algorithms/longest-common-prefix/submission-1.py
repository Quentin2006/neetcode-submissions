class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        # go thorugh all chars in strs[0]
        for i in range(len(strs[0])):
            # go through all other strs
            isPrefix = True
            for j in range(len(strs)):
                if len(strs[j]) > i and strs[j][i] != strs[0][i]:
                    isPrefix = False
            if isPrefix:
                prefix += strs[0][i]
            else:
                break
        return prefix


