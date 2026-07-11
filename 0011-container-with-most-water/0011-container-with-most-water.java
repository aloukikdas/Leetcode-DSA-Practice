class Solution {
    public int maxArea(int[] height) {
        int l=0;
        int r=height.length-1;
        int max_a=0;
        while (l<r){
            int curr_w=r-l;
            int curr_h=Math.min(height[l],height[r]);
            int curr_a=curr_w*curr_h;
            if (curr_a>max_a){max_a=curr_a;}
            if (height[l]<height[r]){l++;}
            else{r--;}
        }
        return max_a;
    }
}