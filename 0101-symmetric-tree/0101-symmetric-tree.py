# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSymmetric(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        """
        if not root:
            return True
        def checkMirror(left,right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            if left.val!=right.val:
                return False
            outer=checkMirror(left.left,right.right)
            inner=checkMirror(left.right,right.left)
            return outer and inner
        return checkMirror(root.left,root.right)
        """
        # FOLLOW UP
        if not root:
            return True
        q=deque([(root.left,root.right)])
        while q:
            left,right=q.popleft()
            if not left and not right:
                continue
            if not left or not right or left.val!=right.val:
                return False
            q.append((left.left,right.right))
            q.append((left.right,right.left))
        return True