class Solution(object):
    def minMoves(self, classroom, energy):
        """
        :type classroom: List[str]
        :type energy: int
        :rtype: int
        """
        m, n = len(classroom), len(classroom[0])
        litter_idx = [[-1] * n for _ in range(m)]
        start_r = start_c = 0
        litter_count = 0
        for r in range(m):
            for c in range(n):
                if classroom[r][c] == 'S':
                    start_r, start_c = r, c
                elif classroom[r][c] == 'L':
                    litter_idx[r][c] = litter_count
                    litter_count += 1
        target_mask = (1 << litter_count) - 1
        if target_mask == 0:
            return 0
        visited = [[[-1] * (target_mask + 1) for _ in range(n)] for _ in range(m)]
        visited[start_r][start_c][0] = energy
        q = collections.deque([(start_r, start_c, 0, energy)])
        moves = 0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while q:
            for _ in range(len(q)):
                r, c, mask, cur_energy = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and classroom[nr][nc] != 'X':
                        nxt_energy = cur_energy - 1
                        if nxt_energy < 0:
                            continue
                        cell = classroom[nr][nc]
                        nxt_mask = mask
                        if cell == 'R':
                            nxt_energy = energy
                        elif cell == 'L':
                            nxt_mask |= (1 << litter_idx[nr][nc])
                            if nxt_mask == target_mask:
                                return moves + 1
                        if nxt_energy > visited[nr][nc][nxt_mask]:
                            visited[nr][nc][nxt_mask] = nxt_energy
                            q.append((nr, nc, nxt_mask, nxt_energy))         
            moves += 1
        return -1