class PuzzleState:
    """
    Represents the state of the 8-puzzle board.
    """
    def __init__(self, board, parent=None, move=None, depth=0):
        self.board = tuple(board)  # Use tuple for immutability and hashability
        self.parent = parent
        self.move = move
        self.depth = depth
        self.zero_index = self.board.index(0)

    def __eq__(self, other):
        return self.board == other.board

    def __hash__(self):
        return hash(self.board)

    def __lt__(self, other):
        return self.board < other.board

    def __repr__(self):
        return str(self.board)

    def is_goal(self, goal_state):
        return self.board == goal_state

    def get_neighbors(self):
        """
        Generate all valid neighboring states.
        """
        neighbors = []
        row, col = divmod(self.zero_index, 3)
        directions = [
            (-1, 0, 'UP'),    # Up
            (1, 0, 'DOWN'),   # Down
            (0, -1, 'LEFT'),  # Left
            (0, 1, 'RIGHT')   # Right
        ]
        for dr, dc, move in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_zero_index = new_row * 3 + new_col
                new_board = list(self.board)
                # Swap zero with the tile
                new_board[self.zero_index], new_board[new_zero_index] = new_board[new_zero_index], new_board[self.zero_index]
                neighbors.append(PuzzleState(new_board, self, move, self.depth + 1))
        return neighbors