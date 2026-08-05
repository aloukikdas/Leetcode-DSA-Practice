class Solution {
    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> ans=new ArrayList<>();
        backtrack(1, new ArrayList<>(), ans, n, k);
        return ans;
    }
    private void backtrack(int start, List<Integer> curr, List<List<Integer>>ans, int n, int k){
        if (curr.size()==k){
            ans.add(new ArrayList<>(curr));
            return;
        }
        for (int i=start;i<=n;i++){
            curr.add(i);
            backtrack(i+1,curr,ans,n,k);
            curr.remove(curr.size()-1);
        }
    }
}