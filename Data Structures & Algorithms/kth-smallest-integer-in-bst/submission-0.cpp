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
    int kthSmallest(TreeNode* root, int k) {
        if (k == 0) return -1;

        return kthSmallest(root, k);
    }
    int kthSmallest(TreeNode * root, int k) {
        // 1-indexed
        if (k == 1) return root -> val;

        int l = kthSmallest(root -> left, --k);
        int r = kthSmallest(root -> right, --k);

        return min(l, r);
    }
};
