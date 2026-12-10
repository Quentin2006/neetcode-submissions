class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        use a sliding windows, convert window to Counter()

        check if Counter(s1) == Counter(s2_window)
        """

        window_size = len(s1)

        for i in range(len(s2)-window_size+1):
            if Counter(s2[i:i+window_size]) == Counter(s1):
                return True

        return False

        