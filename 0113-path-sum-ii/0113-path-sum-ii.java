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
    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        List<List<Integer>> results = new ArrayList<>();
        List<Integer> currentPath = new ArrayList<>();
        dfs(root, targetSum, currentPath, results);
        return results;
    }
    private void dfs(TreeNode node, int remainingSum, List<Integer> currentPath, List<List<Integer>> results) {
        if (node == null) {
            return;
        }
        currentPath.add(node.val);
        if (node.left == null && node.right == null && remainingSum == node.val) {
            results.add(new ArrayList<>(currentPath));
        } else {
            dfs(node.left, remainingSum - node.val, currentPath, results);
            dfs(node.right, remainingSum - node.val, currentPath, results);
        }
        currentPath.remove(currentPath.size() - 1);
    }
}