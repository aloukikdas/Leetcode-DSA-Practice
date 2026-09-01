class Solution {
    public int minMoves(String[] classroom, int energy) {
        int m = classroom.length;
        int n = classroom[0].length();
        int[][] litterIdx = new int[m][n];
        for (int[] row : litterIdx) {
            Arrays.fill(row, -1);
        }
        int startR = 0, startC = 0, litterCount = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = classroom[r].charAt(c);
                if (ch == 'S') {
                    startR = r;
                    startC = c;
                } else if (ch == 'L') {
                    litterIdx[r][c] = litterCount++;
                }
            }
        }
        int targetMask = (1 << litterCount) - 1;
        if (targetMask == 0) return 0;
        int[][][] visited = new int[m][n][targetMask + 1];
        for (int[][] row : visited) {
            for (int[] cell : row) {
                Arrays.fill(cell, -1);
            }
        }
        visited[startR][startC][0] = energy;
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[]{startR, startC, 0, energy});
        int moves = 0;
        int[][] directions = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                int[] curr = q.poll();
                int r = curr[0], c = curr[1], mask = curr[2], curEnergy = curr[3];
                for (int[] dir : directions) {
                    int nr = r + dir[0];
                    int nc = c + dir[1];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && classroom[nr].charAt(nc) != 'X') {
                        int nxtEnergy = curEnergy - 1;
                        if (nxtEnergy < 0) continue;
                        char cell = classroom[nr].charAt(nc);
                        int nxtMask = mask;
                        if (cell == 'R') {
                            nxtEnergy = energy;
                        } else if (cell == 'L') {
                            nxtMask |= (1 << litterIdx[nr][nc]);
                            if (nxtMask == targetMask) {
                                return moves + 1;
                            }
                        }
                        if (nxtEnergy > visited[nr][nc][nxtMask]) {
                            visited[nr][nc][nxtMask] = nxtEnergy;
                            q.add(new int[]{nr, nc, nxtMask, nxtEnergy});
                        }
                    }
                }
            }
            moves++;
        }
        return -1;
    }
}