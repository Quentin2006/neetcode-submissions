class Solution:
    def compress(self, s: List[str]) -> int:
        """

        abbbcddee
        l  
         r

        deque a, queue a
        bbbcddeea
        l
         r


        seek r till s[l] != s[r]
        bbbcddeea
        l  
           r
        
        deque s[0:r+1], and queue b3, and set r = 1
        cddeeab3
        l  
         r
        

        ddeeab3c
        l  
         r

        ddeeab3c
        l  
          
          r
        eeab3cd2
        l  
          r

        ab3cd2e2

        do that till s[0] == the start char

        so we dont even need l, we just need r
        """

        first = s[0]

        r = 0

        # start the loop by getting rid of the first char
        # seek r till s[0] != s[r]
        curChar = first
        while r < len(s) and s[0] == s[r]:
            r += 1
        # deque s[0:r], and queue b3, and set r = 1
        del s[0:r]

        if r > 1:
            for c in curChar + str(r):
                s.append(c)
        else:
            s.append(curChar)

        r=0
        while s[0] != first:
            # start the loop by getting rid of the first char
            # seek r till s[0] != s[r]
            curChar = s[0]
            while r < len(s) and s[r] != first and s[0] == s[r]:
                r += 1

            # deque s[0:r], and queue b3, and set r = 1
            del s[0:r]
    
            if r > 1:
                for c in curChar + str(r):
                    s.append(c)
            else:
                s.append(curChar)

            r = 0

        return len(s)
