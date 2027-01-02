class Solution {
    public void nextPermutation(int[] nums) {
        int n = nums.length;
        int selected = -1;
        for (int i = n-1; i>0;i--){
            if (nums[i]>nums[i-1]){
                selected = i-1;
                break;
            }
        }
        if (selected!=-1){
            for (int j = n-1; j>selected;j--){
                if (nums[j]>nums[selected]){
                    int temp = nums[selected];
                    nums[selected]=nums[j];
                    nums[j]=temp;
                    break;
                }
            }
        }
        int l = selected+1;
        int r = n-1;
        while (l<r){
            int temp = nums[l];
            nums[l] = nums[r];
            nums[r] = temp;
            l++; r--;
        }

    }
}