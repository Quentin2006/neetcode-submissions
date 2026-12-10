class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        if (s.length() == 0) return 0;
        if (s.length() == 1) return 1;


        /* 
            input: cdd
            l = c
            r = 
        */  

        // have 2 pointer r and l
        int l = 0;
        int r = s.length();

        // while l < r
        while (l < r) {
            // maps char to occuranced in str
            unordered_map<char, int> freq;

            // holds duplicate chars
            vector <char> dup;
            // fill hashmap
            for (int i = l; i < r; ++i) {
                if (freq[s[i]])
                    dup.push_back(s[i]);
                
                ++freq[s[i]];
            }
            // if there are duplicates thgat match l || r ptr, move l || r ptr
            if (dup.size() > 0) {
                    for (const char c : dup) {
                        if (c == s[l]) ++l;
                        else if (c == s[r-1]) --r;
                        else {
                            --r;
                            --l;
                        }
                    }
            }
            else return r-l;
        }

        return -1;
    }
};
