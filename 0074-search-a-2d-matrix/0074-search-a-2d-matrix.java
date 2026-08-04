class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int m=matrix.length;
        int n=matrix[0].length;
        if (matrix==null || m==0){return false;}
        int left=0;
        int right=(m*n)-1;
        while (left<=right){
            int mid=(left+right)/2;
            int row=mid/n;
            int col=mid%n;
            int M=matrix[row][col];
            if (M==target){return true;}
            else if (M<target){left=mid+1;}
            else{right=mid-1;}
        }
        return false;
    }
}