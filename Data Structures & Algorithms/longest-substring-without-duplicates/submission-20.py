class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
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
          3 < =

        """

        if len(s) == 0:
            return 0

        windowSize = 1
        maxWindowSize = 1

        i = 0
        while i + windowSize <= len(s):
            # go until lthe window has dup chars
            while len(Counter(s[i:i+windowSize])) == windowSize:
                windowSize += 1

            # now windowSize is 1 greater than the actual len of the str, so 
            # we can update the max, and move i forward

            maxWindowSize = max(maxWindowSize, windowSize-1)

            i += 1

        return maxWindowSize


