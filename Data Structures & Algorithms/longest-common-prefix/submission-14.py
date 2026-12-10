class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        res = ''
        curCharIdx = 0
        curChar = strs[0][curCharIdx]
        while curCharIdx < len(strs[0]):
            for s in strs:
                c = s[curCharIdx]
                print(c)
                if c != curChar:
                    return res
            res += curChar
            curCharIdx += 1
            curChar = strs[0][curCharIdx]

        return res