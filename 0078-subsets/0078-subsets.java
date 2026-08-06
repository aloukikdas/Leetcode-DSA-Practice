class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> ans=new ArrayList<>();
        ans.add(new ArrayList<>());
        for (int num:nums){
            int Size=ans.size();
            for (int i=0;i<Size;i++){
                List<Integer> existing=ans.get(i);
                List<Integer> neww=new ArrayList<>(existing);
                neww.add(num);
                ans.add(neww);
            }
        }
        return ans;
    }
}