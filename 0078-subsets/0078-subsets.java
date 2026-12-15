class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        List<Integer> subset = new ArrayList<>();
        subSequence(res, 0, nums, subset);
        return res;
    }

    public void subSequence(List<List<Integer>> res, int ind, int[] nums, List<Integer> subset) {

        if (ind == nums.length) {
            res.add(new ArrayList<>(subset));
            return;
        }

        // Take the current element
        subset.add(nums[ind]);
        subSequence(res, ind + 1, nums, subset);

        // Backtrack (remove the current element)
        subset.remove(subset.size() - 1);

        // Not take the current element
        subSequence(res, ind + 1, nums, subset);
    }
}