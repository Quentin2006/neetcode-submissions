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
    vector<int> rightSideView(TreeNode* root) {
        vector<int>result;
        if (!root) return result;

        //find right most node in each level.
        rightSideVeiw(root, result);

        return result;
    }

    int rightSideVeiw(TreeNode * root, vector<int> & result) {
        if (!root) return 0;

        // traverse right
        result.push_back(root -> val);

        return rightSideVeiw(root -> right, result);
    }
};
