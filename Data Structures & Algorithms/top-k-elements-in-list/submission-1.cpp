class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        // key: int, value: frequency of int
        map <int, int> fre;

        for (int i = 0; i < nums.size(); ++i) 
            ++fre[nums[i]];

        int * arr = new int [k];
        for (int i = 0; i < k; ++i) arr[i] = 0;

        
        vector <int> result;
        if (fre.size() == 1) {
            result.push_back(nums[0]);
            return result;
        }
        

        for (auto i : fre) {
            for (int j = 0; j < k-1; ++j) 
                if (i.second > fre[arr[j]] && arr[j] != i.first) {
                    cout << i.second << " " << fre[arr[j]] << endl;
                    cout << i.first << " " << arr[j] << endl;
                    int hold = arr[j];
                    arr[j] = i.first;
                    if (j+1 < k) 
                        arr[j+1] = hold;
                }
        }

        

        for (int i = 0; i < k; ++i) 
            result.push_back(arr[i]);

        return result;

    }
};
