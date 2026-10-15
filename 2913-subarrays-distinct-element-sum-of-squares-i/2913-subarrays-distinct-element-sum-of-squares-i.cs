public class Solution {
    public int SumCounts(IList<int> nums) {
        int total=0;
        int n=nums.Count;
        for (int i=0;i<n;i++){
            HashSet<int> d_element=new HashSet<int>();
            for (int j=i;j<n;j++){
                d_element.Add(nums[j]);
                int d_len=d_element.Count;
                total+=d_len*d_len;
            }
        }
        return total;
    }
}