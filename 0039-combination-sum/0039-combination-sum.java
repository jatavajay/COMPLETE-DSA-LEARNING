class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
    List<List<Integer>> result = new ArrayList<>();
    List<Integer> subset = new ArrayList<>();
    find_Candidate(0, candidates, target,subset, result, 0);
    return result;

    }
    public void find_Candidate(int i, int[] candidates, int target, List<Integer> subset, List<List<Integer>> result, int sum ){
        if (i>=candidates.length){
            if (sum==target){
                result.add(new ArrayList(subset));
                return ;
            }
            return ;
        }
        if (sum==target){
            result.add(new ArrayList(subset));
            return ;
        }
        if (sum>target){
            return ;
        }
        subset.add(candidates[i]);
        int total = sum + candidates[i];
        find_Candidate(i, candidates, target,subset, result, total);

        subset.remove(subset.size() - 1);
        total = sum;
        find_Candidate(i+1, candidates, target,subset, result, total);

    }
}