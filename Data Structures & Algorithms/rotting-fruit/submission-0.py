class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        # how far is the farthest fresh fruit from a rotten fruit?
        fresh = 0
        q = deque()
        time = 0 

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                # count fresh fruit as we go
                if grid[r][c] == 0:
                    continue
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append([r, c])
        
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        while q and fresh > 0:
            # one round of rot spread
            for i in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    row, col, = dr + r, dc + c
                    if (row in range(len(grid)) 
                        and col in range(len(grid[0]))
                        and grid[row][col] == 1
                    ):
                        grid[row][col] = 2
                        q.append([row, col])
                        fresh -= 1
            time += 1
        return time if fresh == 0 else -1