class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        sort(nums.begin(), nums.end());

        for (auto num : nums) 
            cout << num << endl;


        int longest = 0;
        int temp = 0;
        for (int i = 0; i < nums.size(); ++i) {
            if (i+1 >= nums.size()-1) {
                ++temp;
                ++temp;
                if (longest < temp)
                    longest = temp;
                return longest;
            }

            else if (nums[i] + 1 == nums[i+1])  
                ++temp;
            
            else if (nums[i] != nums[i+1] && temp > longest) {
                ++temp;
                longest = temp;
                temp = 0;
            }
            
            
        }

        return longest;

    }
};
