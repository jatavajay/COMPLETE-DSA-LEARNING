class Solution {
    public int maxProduct(int[] nums) {
        int curr_max = nums[0];
        int curr_min = nums[0];
        int maxi = nums[0];

        for (int i = 1; i < nums.length; i++) {

            if (nums[i] < 0) {
                int temp = curr_max;
                curr_max = curr_min;
                curr_min = temp;
            }

            curr_max = Math.max(nums[i], curr_max * nums[i]);
            curr_min = Math.min(nums[i], curr_min * nums[i]);

            maxi = Math.max(maxi, curr_max);
        }

        return maxi;
    }
}