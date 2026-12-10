/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    bool isValidBST(TreeNode* root) {
        if (!root) return true;
        if (!root -> left && !root -> right) return true;

        bool is_valid = true;

        if (root -> left) {
            // find max val in left sub tree
            int max_val = get_max(root -> left);
            cout << max_val;
            // if isvalid is true, set 
            if (is_valid) 
                is_valid = max_val < root -> val;
                // max val < roots val
        }

        if (root -> right) {
            // find min val in left sub tree
            int min_val = get_min(root -> right);
            cout << min_val;
            // if isvalid is true, set 
            if (is_valid)
                is_valid = min_val > root -> val;
                // min val >= roots val
        }

        isValidBST(root -> left);
        isValidBST(root -> right);

        return is_valid;
    }

    int get_min(TreeNode * root) {
        if (!root) return 0;

        int min_val = 1001;

        min_val = min(root -> val, min_val);

        get_min(root -> left);
        get_min(root -> right);

        return min_val;
    }

    int get_max(TreeNode * root) {
        if (!root) return 0;

        int max_val = -1001;

        max_val = max(root -> val, max_val);

        get_max(root -> left);
        get_max(root -> right);

        return max_val;
    }

};
