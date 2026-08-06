class Solution {
    public boolean exist(char[][] board, String word) {
        int row=board.length;
        int col=board[0].length;
        for (int r=0;r<row;r++){
            for (int c=0;c<col;c++){
                if(board[r][c]==word.charAt(0) && dfs(r,c,0,row,col,board,word)){
                    return true;
                }
            }
        }
        return false;
    }
    private boolean dfs(int r,int c,int i,int row,int col,char[][] board,String word){
        if (i==word.length()){return true;}
        if (r<0 || r>=row ||c<0||c>=col||board[r][c]!=word.charAt(i)){
            return false;
        }
        char temp=board[r][c];
        board[r][c]='#';
        boolean found=(dfs(r+1,c,i+1,row,col,board,word)||dfs(r-1,c,i+1,row,col,board,word)||dfs(r,c+1,i+1,row,col,board,word)||dfs(r,c-1,i+1,row,col,board,word));
        board[r][c]=temp;
        return found;
    }
}