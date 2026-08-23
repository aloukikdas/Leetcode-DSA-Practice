# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, inorder, postorder):
        """
        :type inorder: List[int]
        :type postorder: List[int]
        :rtype: Optional[TreeNode]
        """
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        
        def build(in_start, in_end):
            if in_start > in_end:
                return None
            root_val = postorder.pop()
            root = TreeNode(root_val)
            split_idx = inorder_map[root_val]
            root.right = build(split_idx + 1, in_end)
            root.left = build(in_start, split_idx - 1)
            return root
        return build(0, len(inorder) - 1)