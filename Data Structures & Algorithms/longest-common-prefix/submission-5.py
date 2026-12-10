class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        for i in range(len(strs)):
            all_same = True
            try:
                cur_char = strs[0][i]
            except:
                break

            for string in strs:
                if string[i] != cur_char:
                    all_same = False
            if all_same:
                res += cur_char
            else:
                break
        return res



