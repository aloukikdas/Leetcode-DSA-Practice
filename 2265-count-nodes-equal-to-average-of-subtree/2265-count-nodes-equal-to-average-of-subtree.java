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
    int matching_node=0;
    public int averageOfSubtree(TreeNode root) {
        post_order(root);
        return matching_node;
    }
    private int[] post_order(TreeNode node){
        if (node==null){return new int[2];}
        int[] l=post_order(node.left);
        int[] r=post_order(node.right);
        int curr_sum=l[0]+r[0]+node.val;
        int curr_count=l[1]+r[1]+1;
        if (curr_sum/curr_count==node.val){
            matching_node++;
        }
        return new int[]{curr_sum,curr_count};
    }
}