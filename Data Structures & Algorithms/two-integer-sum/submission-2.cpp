class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        // key: int, value: index
        unordered_map<int, vector<int>> index_map;

        // key: int, value: frequincy 
        unordered_map<int, int> freq_map;

        // fill maps
        for (int i = 0; i < nums.size(); ++i) {
            index_map[nums[i]].push_back(i);
            ++freq_map[nums[i]];
        }

        // find value 
        for (int & num : nums) {
            int find = target - num;

            // check if its our cur num, if it is, check if we have 2
            if (num == find && freq_map[find] >= 2) 
                return {index_map[find][0], index_map[find][1]};
            
            // if the num exists in map
            if (freq_map[find]) {
                return {index_map[find], index_map[num]};
            }
        }

        return {};
    }
};
