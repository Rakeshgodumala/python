import sys
from collections import deque

def min_moves(grid, M, N, source, destination, move_rule):
    # Directions based on the move_rule
    dx, dy = move_rule
    
    # Possible moves: forward, right, left, backward
    directions = [
        (dx, dy),           # forward
        (dy, -dx),          # right (90 degree clockwise)
        (-dy, dx),          # left (90 degree counterclockwise)
        (-dx, -dy)          # backward (180 degree)
    ]
    
    # BFS setup
    queue = deque([(source[0], source[1], 0)])  # (row, col, moves)
    visited = set()
    visited.add((source[0], source[1]))
    
    # BFS loop
    while queue:
        x, y, moves = queue.popleft()
        
        # Check if we've reached the destination
        if (x, y) == (destination[0], destination[1]):
            return moves
        
        # Explore all 4 possible directions
        for direction in directions:
            new_x, new_y = x + direction[0], y + direction[1]
            
            # Check if the new cell is within bounds and not visited
            if 0 <= new_x < M and 0 <= new_y < N and grid[new_x][new_y] == 0 and (new_x, new_y) not in visited:
                visited.add((new_x, new_y))
                queue.append((new_x, new_y, moves + 1))
    
    # If no path found (though problem assumes a valid path exists)
    return -1

# Input Reading
M, N = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(M)]
source = tuple(map(int, input().split()))
destination = tuple(map(int, input().split()))
move_rule = tuple(map(int, input().split()))

# Function Call to Get the Result
result = min_moves(grid, M, N, source, destination, move_rule)

# Use sys.stdout.write to ensure no extra newline characters
sys.stdout.write(f"{result}")
