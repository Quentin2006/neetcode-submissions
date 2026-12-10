class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int res = 0;
        for (int i = 0; i < s.size(); i++) {
            // maps char to frequency
            unordered_map<char, int> charMap;
            for (int j = i; j < s.size(); j++) {
                if (charMap[s[j]])
                    break;
                
                ++charMap[s[j]];
            }
            res = max(res, charMap.size());
        }
        return res;
    }
};
