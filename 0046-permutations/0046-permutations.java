class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> ans=new ArrayList<>();
        backtrack(ans,new ArrayList<>(),nums);
        return ans;
    }
    private void backtrack(List<List<Integer>> ans, List<Integer> path, int[] nums){
        if (nums.length==path.size()){
            ans.add(new ArrayList<>(path));
            return;
        }
        for (int i = 0; i < nums.length; i++){
            if (path.contains(nums[i])){
                continue;
            }
            path.add(nums[i]);
            backtrack(ans,path,nums);
            path.remove(path.size()-1);
        }
    } 
}