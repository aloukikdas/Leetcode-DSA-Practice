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
    private int postIdx;
    private Map<Integer, Integer> inMap;

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        postIdx = postorder.length - 1;
        inMap = new HashMap<>();
        
        // Cache the inorder indices to prevent O(N^2) search times
        for (int i = 0; i < inorder.length; i++) {
            inMap.put(inorder[i], i);
        }
        
        return build(postorder, 0, inorder.length - 1);
    }
    
    private TreeNode build(int[] postorder, int inStart, int inEnd) {
        // Base case
        if (inStart > inEnd) {
            return null;
        }
        
        // Grab the root and decrement the global pointer
        int rootVal = postorder[postIdx--];
        TreeNode root = new TreeNode(rootVal);
        
        // Find the split point
        int splitIdx = inMap.get(rootVal);
        
        // Build right subtree first, then left subtree
        root.right = build(postorder, splitIdx + 1, inEnd);
        root.left = build(postorder, inStart, splitIdx - 1);
        
        return root;
    }
}