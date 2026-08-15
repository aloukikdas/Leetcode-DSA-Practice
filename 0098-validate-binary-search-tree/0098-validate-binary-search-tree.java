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
    public boolean isValidBST(TreeNode root) {
        return validateNode(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }
    private boolean validateNode(TreeNode node, long minLimit, long maxLimit) {
        if (node == null) {
            return true;
        }
        if (node.val <= minLimit || node.val >= maxLimit) {
            return false;
        }
        boolean leftSideGood = validateNode(node.left, minLimit, node.val);
        boolean rightSideGood = validateNode(node.right, node.val, maxLimit);
        return leftSideGood && rightSideGood;
    }
}