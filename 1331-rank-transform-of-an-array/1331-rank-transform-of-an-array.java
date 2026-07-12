class Solution {
    public int[] arrayRankTransform(int[] arr) {
        int[] sortedArr=arr.clone();
        Arrays.sort(sortedArr);
        HashMap<Integer,Integer> rank_map=new HashMap<>();
        int curr_rank=1;
        for (int num: sortedArr){
            if (!rank_map.containsKey(num)){
                rank_map.put(num,curr_rank);
                curr_rank++;
            }
        }
        int[] ans=new int[arr.length];
        for (int i=0;i<arr.length;i++){
            ans[i]=rank_map.get(arr[i]);
        }
        return ans;
    }
}