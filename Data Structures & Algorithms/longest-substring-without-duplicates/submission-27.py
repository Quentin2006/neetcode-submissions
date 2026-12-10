class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """, Mapping
        we can use an increasing sliding window,

        we can start with size = 1, then increase untill we get a window with 2 repeating chars.

        once we have that, we can just then move the window one forward, keeping track of the longest sliding window

        "zxyzxyz"
         x

        "zxyzxyz"
         xx

        "zxyzxyz"
         xxx

        "zxyzxyz"
          xxxx

        "zxyzxyz"
           xxxx

        "zxyzxyz"
            xxxx

        
        "aab"
         x
        "aab"
          xx
          1
          2
          3

        this approach is O(n^2) time and O(m) space

        this is becuse we are creating the coutner object each window increment

        we can take advanve of teh fact that when increase the iwndwo, we are just adding one leemtn

        this can be taken further
        

        """

        if len(s) == 0:
            return 0

        windowSize = 1
        maxWindowSize = 1

        i = 0
        foundChars = {s[0]:1}

        while i + windowSize < len(s):
            # go until the window has dup chars
            while i + windowSize < len(s) and not s[i+windowSize] in foundChars and len(foundChars) == windowSize:
                if s[i+windowSize] in foundChars:
                    foundChars[s[i+windowSize]] += 1
                else:
                    foundChars[s[i+windowSize]] = 1
                windowSize += 1

            maxWindowSize = max(maxWindowSize, len(foundChars))

            # remomove s[i], and 
            foundChars[s[i]] -= 1
            if foundChars[s[i]] == 0:
                del foundChars[s[i]]
            i += 1
            windowSize -= 1

        return maxWindowSize


