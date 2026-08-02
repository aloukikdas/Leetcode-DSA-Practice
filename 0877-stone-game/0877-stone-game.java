class Solution {
    public boolean stoneGame(int[] piles) {
        /*int n=piles.length;
        Integer[][] memo=new Integer[n][n];
        return getdiff(piles,memo,0,n-1)>0;
    }
    private int getdiff(int[] piles,Integer[][] memo,int left,int right){
        if (left==right){return piles[left];}
        if (memo[left][right]!=null){return memo[left][right];}
        int pleft=piles[left]-getdiff(piles,memo,left+1,right);
        int pright=piles[right]-getdiff(piles,memo,left,right-1);
        memo[left][right]=Math.max(pleft,pright);
        return memo[left][right];*/
        return true;
    }
}