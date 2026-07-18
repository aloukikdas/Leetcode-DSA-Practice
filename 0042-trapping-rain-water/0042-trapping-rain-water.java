class Solution {
    public int trap(int[] height) {
        /*int n=height.length;
        if (n<=2){return 0;}
        int[] left=new int[n];
        int[] right=new int[n];
        left[0]=height[0];
        for (int i=1;i<n;i++){
            left[i]=Math.max(left[i-1],height[i]);
        }
        right[n-1]=height[n-1];
        for (int i=n-2;i>=0;i--){
            right[i]=Math.max(right[i+1],height[i]);
        }
        int total=0;
        for (int i=0;i<n;i++){
            total+=Math.min(left[i],right[i])-height[i];
        }
        return total;*/
        if (height==null || height.length==0){
            return 0;
        }
        int l=0;
        int r=height.length-1;
        int lmax=0;
        int rmax=0;
        int total=0;
        while (l<r){
            if (height[l]<height[r]){
                if (height[l]>=lmax){
                    lmax=height[l];
                }
                else{total+=lmax-height[l];}
                l++;
            }
            else{
                if (height[r]>=rmax){
                    rmax=height[r];
                }
                else{total+=rmax-height[r];}
                r--;
            }
        }
        return total;
    }
}