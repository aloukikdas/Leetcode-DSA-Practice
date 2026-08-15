# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def check_valid(node, floor, ceiling):
            if not node:
                return True
            if node.val <= floor or node.val >= ceiling:
                return False
            is_left_valid = check_valid(node.left, floor, node.val)
            is_right_valid = check_valid(node.right, node.val, ceiling)
            return is_left_valid and is_right_valid
        return check_valid(root, float('-inf'), float('inf'))