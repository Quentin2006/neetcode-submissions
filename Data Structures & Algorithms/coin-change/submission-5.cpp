class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        if (amount == 0) return 0;
        else if (amount < coins[0]) return -1;
        else if (amount % coins[0] == 1) return -1;

        for (int i = coins.size()-1; i >= 0; --i) {
            if (amount >= coins[i]) 
                return coinChange(coins, amount - coins[i]) + 1;
        }
    }
};
