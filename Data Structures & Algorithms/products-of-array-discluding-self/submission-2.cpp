class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {

        vector <int> res;

        int product = 1;
        for (int i = 0; i < nums.size(); ++i) 
            product *= nums[i];
        
        for (int i = 0; i < nums.size(); ++i) {
            if (nums[i] == 0) {
                int prod = 1;
                for (int num : nums) 
                    if (num != 0) {
                        if (prod == 0) 
                            prod += num;
                        else 
                            prod *= num;
                    }
                
                res.push_back(prod);
            }
            else 
                res.push_back(product/nums[i]);
        }
        return res;

    }
};
