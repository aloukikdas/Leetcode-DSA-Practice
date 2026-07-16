class Solution {
    public void solveSudoku(char[][] board) {
        boolean[][] rows = new boolean[9][10];
        boolean[][] cols = new boolean[9][10];
        boolean[][] boxes = new boolean[9][10];
        for (int i = 0; i < 9; i++) {
            for (int j = 0; j < 9; j++) {
                if (board[i][j] != '.') {
                    int num = board[i][j] - '0';
                    int boxIndex = (i / 3) * 3 + j / 3;
                    rows[i][num] = true;
                    cols[j][num] = true;
                    boxes[boxIndex][num] = true;
                }
            }
        }
        solve(board, rows, cols, boxes, 0, 0);
    }
    private boolean solve(char[][] board, boolean[][] rows, boolean[][] cols, boolean[][] boxes, int r, int c) {
        if (r == 9) return true; 
        if (c == 9) return solve(board, rows, cols, boxes, r + 1, 0); 
        if (board[r][c] != '.') return solve(board, rows, cols, boxes, r, c + 1);
        int boxIndex = (r / 3) * 3 + c / 3;
        for (int num = 1; num <= 9; num++) {
            if (!rows[r][num] && !cols[c][num] && !boxes[boxIndex][num]) {
                board[r][c] = (char)(num + '0');
                rows[r][num] = true;
                cols[c][num] = true;
                boxes[boxIndex][num] = true;
                if (solve(board, rows, cols, boxes, r, c + 1)) return true;
                board[r][c] = '.';
                rows[r][num] = false;
                cols[c][num] = false;
                boxes[boxIndex][num] = false;
            }
        }
        return false;
    }
}