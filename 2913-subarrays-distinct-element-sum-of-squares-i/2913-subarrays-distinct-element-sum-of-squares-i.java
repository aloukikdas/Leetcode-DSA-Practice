class Solution {
    public int sumCounts(List<Integer> nums) {
        int total=0;
        int n=nums.size();
        for (int i=0;i<n;i++){
            Set<Integer> d_element=new HashSet<>();
            for (int j=i;j<n;j++){
                d_element.add(nums.get(j));
                int d_len=d_element.size();
                total+=d_len*d_len;
            }
        }
        return total;
    }
}