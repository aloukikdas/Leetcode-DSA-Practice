# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def averageOfSubtree(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        self.matching_nodes=0
        def post_order(node):
            if not node:
                return 0,0
            left_sum,left_count=post_order(node.left)
            right_sum,right_count=post_order(node.right)
            curr_sum=left_sum+right_sum+node.val
            curr_count=left_count+right_count+1
            if curr_sum//curr_count==node.val:
                self.matching_nodes+=1;
            return curr_sum,curr_count
        post_order(root)
        return self.matching_nodes
        