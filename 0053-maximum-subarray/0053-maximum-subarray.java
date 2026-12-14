class Solution {
    public int maxSubArray(int[] nums) {
        // kadane's Algo
        int maxi = Integer.MIN_VALUE;
        int total = 0;

        for (int i : nums) {
            total += i;
            maxi = Math.max(maxi, total);

            if (total < 0) {
                total = 0;
            }
        }

        return maxi;
    }
}