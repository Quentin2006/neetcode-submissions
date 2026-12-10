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
        
        if (root -> left && root -> left -> val >= root -> val) {
            is_valid = false;
            return is_valid;
        }
        if (root -> right && root -> right -> val <= root -> val) {
            is_valid = false;
            return is_valid;
        }

        if (is_valid) is_valid = isValidBST(root -> left);
        if (is_valid) is_valid = isValidBST(root -> right);

        return is_valid;

    }

};
