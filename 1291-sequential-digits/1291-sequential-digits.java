class Solution {
    public List<Integer> sequentialDigits(int low, int high) {
        List<Integer> ans=new ArrayList<>();
        String master="123456789";
        int Max=String.valueOf(high).length();
        int Min=String.valueOf(low).length();
        for (int length=Min;length<=Max;length++){
            for (int start=0;start<=9-length;start++){
                String sub=master.substring(start,start+length);
                int num=Integer.parseInt(sub);
                if (num>=low && num<=high){
                    ans.add(num);
                }
            }
        }
        return ans;
    }
}