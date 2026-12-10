class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        // maps int to the frequency of ints
        map <int, int> count;

        for (const auto & i : nums)
            ++count[i];


        int * arr = new int [k];
        for (int i = 0; i < k; ++i) arr[i] = -1;

        vector <int> result;
        if (k==1) {
            result.push_back(nums[0]);
            return result;
        }

        for (const auto & i : count) {
            for (int j = 0; j < k-1; ++j) {
                if (i.second > arr[j]) {
                    if (j < k) {
                        int hold = arr[j];
                        arr[j+1] = hold;
                    }
                    arr[j] = i.first;
                }
            }
        }
        
        
        for (int i = 0; i < k; ++i) 
            result.push_back(arr[i]);

        return result;
    }
};
