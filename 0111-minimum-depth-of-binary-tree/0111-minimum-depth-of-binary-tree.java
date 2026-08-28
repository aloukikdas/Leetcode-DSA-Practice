/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    public int minDepth(TreeNode root) {
        if (root == null) {
            return 0;
        }
        
        Queue<TreeNode> q = new LinkedList<>();
        q.add(root);
        int currentDepth = 1;
        
        while (!q.isEmpty()) {
            int levelSize = q.size();
            
            // Process everything on the current horizontal level
            for (int i = 0; i < levelSize; i++) {
                TreeNode curr = q.poll();
                
                // The absolute first leaf we see triggers the end of the program
                if (curr.left == null && curr.right == null) {
                    return currentDepth;
                }
                
                if (curr.left != null) {
                    q.add(curr.left);
                }
                if (curr.right != null) {
                    q.add(curr.right);
                }
            }
            
            // We finished scanning this level, step down one more layer
            currentDepth++;
        }
        
        return 0;
    }
}