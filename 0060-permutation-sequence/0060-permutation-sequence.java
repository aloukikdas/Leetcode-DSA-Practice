class Solution {
    public String getPermutation(int n, int k) {
        StringBuilder ans=new StringBuilder();
        int fact=1;
        k--;
        List<Integer>nums=new ArrayList<>();
        for (int i=1;i<n;i++){
            fact*=i;
        }
        for (int i=1;i<=n;i++){
            nums.add(i);
        }
        for (int i=n-1;i>=0;i--){
            int idx=k/fact;
            ans.append(nums.remove(idx));
            k%=fact;
            if (i>0){
                fact/=i;
            }
        }
        return ans.toString();
    }
}