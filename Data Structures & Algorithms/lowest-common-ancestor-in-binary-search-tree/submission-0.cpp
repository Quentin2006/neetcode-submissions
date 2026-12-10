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
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {

        // find path from 
        // add to vector 
        vector<TreeNode*> p_path = root_path(root, p -> val);
        vector<TreeNode*> q_path = root_path(root, q -> val);

        vector<int> result;
        // search vector for last occuracne of duplicate data
        for (int i = min(p_path.size(), q_path.size()); i >= 0; --i) {
            if (p_path[i] -> val == q_path[i] -> val) 
                return p_path[i];
        }

        return -1;
    }

    vector<TreeNode*> root_path(TreeNode * root, int val) {
        vector<TreeNode*> cur_path;

        if (root -> val == val) {
            cur_path.push_back(val);
            return cur_path;
        }

        else if (root -> val > val) {
            cur_path.push_back(root);
            root_path(root -> left);
        }

        else (root -> val < val) {
            cur_path.push_back(root);
            root_path(root -> right);
        }

    }
};
