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
    vector<int> result;

    vector<int> rightSideView(TreeNode* root) {
        rightSideVeiw(root, 0);
        return result;
    }

    void rightSideVeiw(TreeNode * root, int depth) {
        if (!root) return; 

        if (result.size() == depth) 
            result.push_back(root -> val);
        
        rightSideVeiw(root -> right, depth + 1);
        rightSideVeiw(root -> right, depth + 1);
    }
};
