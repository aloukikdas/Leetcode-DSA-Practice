# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def levelOrderBottom(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if not root:
            return []
        res = deque()
        q = deque([root])
        while q:
            level_size = len(q)
            current_level = []
            for _ in range(level_size):
                curr = q.popleft()
                current_level.append(curr.val)
                
                # Send the children to the back of the line for the next round
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
                    
            # The Magic Trick: Push the completed level to the FRONT of our results
            res.appendleft(current_level)
            
        # Convert the deque back to a standard list for LeetCode's expected return type
        return list(res)