class Solution {
    public List<List<String>> solveNQueens(int n) {
        List<List<String>> ans=new ArrayList<>();
        char[][] board=new char[n][n];
        for (int i=0;i<n;i++){
            for (int j=0;j<n;j++){
                board[i][j]='.';
            }
        }
        Set<Integer> cols=new HashSet<>();
        Set<Integer> posd=new HashSet<>();
        Set<Integer> negd=new HashSet<>();
        backtrack(0,n,ans,board,cols,posd,negd);
        return ans;
    }
    private void backtrack(int r,int n,List<List<String>> ans,char[][] board,Set<Integer> cols,Set<Integer> posd,Set<Integer> negd){
        if (r==n){
            List<String> temp=new ArrayList<>();
            for (int i=0;i<n;i++){
                temp.add(new String(board[i]));
            }
            ans.add(temp);
            return;
        }
        for (int c=0;c<n;c++){
            if (cols.contains(c) || posd.contains(r+c) || negd.contains(r-c)){
                continue;
            }
            board[r][c]='Q';
            cols.add(c);
            posd.add(r+c);
            negd.add(r-c);
            backtrack(r+1,n,ans,board,cols,posd,negd);
            board[r][c]='.';
            cols.remove(c);
            posd.remove(r+c);
            negd.remove(r-c);
        }
    }
}