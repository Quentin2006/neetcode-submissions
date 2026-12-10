# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root: return False
        if self.sameTree(root, subRoot): return True
        # for all notes in the tree using bfs
        # if this nodes roots subtree == subRoot return true
        # else return false
        return self.sameTree(root.left, subRoot) or self.sameTree(root.right, subRoot)
    
    def sameTree(self, root, subRoot):

        if not root and not subRoot: return True
        if not root: return False
        if not subRoot: return False

        if root.val != subRoot.val: return False

        return self.sameTree(root.left, subRoot.left) and self.sameTree(root.right, subRoot.right)