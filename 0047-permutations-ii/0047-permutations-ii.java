class Solution {
    public List<List<Integer>> permuteUnique(int[] nums) {
        List<List<Integer>> ans=new ArrayList<>();
        Arrays.sort(nums);
        int n=nums.length;
        boolean[] used= new boolean[n];
        backtrack(ans,new ArrayList<>(),nums,n,used);
        return ans;
    }
    private void backtrack(List<List<Integer>> ans,List<Integer> path, int[] nums, int n, boolean[] used){
        if (nums.length==path.size()){
            ans.add(new ArrayList<>(path));
            return;
        }
        for (int i=0;i<n;i++){
            if (used[i]==true){
                continue;
            }
            if (i>0 && nums[i]==nums[i-1] && !used[i-1]){
                continue;
            }
            used[i]=true;
            path.add(nums[i]);
            backtrack(ans,path,nums,n,used);
            path.remove(path.size()-1);
            used[i]=false;

        }
        

    }
}