class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        // key: val, value: index
        unordered_map<int, int> index_map;

        // fill maps
        for (int i = 0; i < nums.size(); ++i) 
            index_map[nums[i]] = i;
        

        // find value 
        for (int i = 0; i < nums.size(); ++i) {
            int find = target - nums[i];

            if (index_map[find] && nums[i] != i) 
                return {i, index_map[find]};
            
        }

        return {};
    }
};
