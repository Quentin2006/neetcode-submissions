class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s)-1
        has_skipped = False

        while l < r:
            if s[l] != s[r]:
                if not has_skipped:
                    if s[l+1] == s[r] and s[l] == s[r-1]:
                        pass
                    elif s[l+1] == s[r]:
                        has_skipped = True
                        l+=1
                    elif s[l] == s[r-1]:
                        has_skipped = True
                        r-=1
                    else: 
                        return False
                else:
                    return False
            l+=1
            r-=1

        return True
