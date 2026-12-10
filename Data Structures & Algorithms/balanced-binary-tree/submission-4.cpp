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
    bool isBalanced(TreeNode* root) {
        cout << longest_height(root) << endl << shortest_height(root);
        if (longest_height(root) - shortest_height(root) > 1) return false;
        return true;
    }

    int shortest_height(TreeNode * root) {
        if (!root) return 0;
        if (!root -> left && root -> right) return 1;

        return min(shortest_height(root -> left), shortest_height(root -> right)) + 1;
    }

    int longest_height(TreeNode * root) {
        if (!root) return 0;

        return max(longest_height(root -> left), longest_height(root -> right)) + 1;
    }

};
