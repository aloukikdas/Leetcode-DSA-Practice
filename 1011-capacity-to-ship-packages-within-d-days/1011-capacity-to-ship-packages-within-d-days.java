class Solution {
    public int shipWithinDays(int[] weights, int days) {
        int l=0;
        int r=0;
        for (int w:weights){
            if (w>l){l=w;}
            r+=w;
        }
        while(l<r){
            int mid=l+(r-l)/2;
            int neededDays=1;
            int curr_w=0;
            for (int w:weights){
                if (curr_w+w>mid){
                    neededDays++;
                    curr_w=0;
                }
                curr_w+=w;
            }
            if (neededDays<=days){r=mid;}
            else{l=mid+1;}
        }
        return l;
    }
}