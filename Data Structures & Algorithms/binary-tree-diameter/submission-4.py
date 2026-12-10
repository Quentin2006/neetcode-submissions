# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # get depth of left and right node, keep max depth left + depth right
        if not root or not root.left or not root.right: return 0

        return max(self.depth(root.left) + self.depth(root.right), self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))

    def depth(self, root):
        if not root: return 0
        return max(self.depth(root.left)+1, self.depth(root.right)+1)