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
    int maxSum = Integer.MIN_VALUE;;
    public int maxPathSum(TreeNode root) {
        traversePath(root);
        return maxSum;
    }

    public int traversePath(TreeNode root) {
        if (root == null) {
            return 0;
        }

        int leftSum = Math.max(0, traversePath(root.left));
        int rightSum = Math.max(0, traversePath(root.right));

        // Maximum path passing through current node
        int currentSum = root.val + leftSum + rightSum;

        maxSum = Math.max(maxSum, currentSum);

        // Return the maximum one-sided path to the parent
        return root.val + Math.max(leftSum, rightSum);
    }
}