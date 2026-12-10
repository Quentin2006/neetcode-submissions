class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        use a sliding windows, convert window to Counter()

        check if Counter(s1) == Counter(s2_window)
    
        Time: O(nk), k == len(s1), n == len(s2)
        """
        """
        window_size = len(s1)
        for i in range(len(s2)-window_size+1): # O(n), where n == len(s2)
            if Counter(s2[i:i+window_size]) == Counter(s1): # O(k), where k == len(s1)
                return True

        return False
        """

        window_size = len(s1)
        s1_count = Counter(s1)
        s2_count = Counter(s2[:window_size])

        print(s1, s2)
        for i in range(len(s2)-window_size+1): # O(n), where n == len(s2)
            print(s1_count, s2_count)
            if s2_count == s1_count: 
                return True

            if i+window_size >= len(s2):
                break
            # remove char at s2[i]
            # add char at s2[i+window_size]
            s2_count[s2[i]] -= 1
            s2_count[s2[i+window_size]] += 1

            if s2_count[s2[i]] == 0:
                del s2_count[s2[i]]

        return False

        