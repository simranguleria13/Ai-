import tkinter as tk
from tkinter import messagebox
import random
from search import solve_bfs, solve_a_star
from state import PuzzleState

class PuzzleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("8-Puzzle Solver")
        self.goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)
        self.current_state = list(self.goal_state)
        self.tiles = []
        self.create_widgets()
        self.update_board()

    def create_widgets(self):
        # Frame for the board
        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack(pady=10)

        # Create 3x3 grid of buttons
        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(self.board_frame, text="", width=4, height=2, font=("Arial", 24),
                                command=lambda r=i, c=j: self.tile_click(r, c))
                btn.grid(row=i, column=j, padx=5, pady=5)
                row.append(btn)
            self.tiles.append(row)

        # Control buttons
        self.control_frame = tk.Frame(self.root)
        self.control_frame.pack(pady=10)

        self.randomize_btn = tk.Button(self.control_frame, text="Randomize", command=self.randomize_board)
        self.randomize_btn.pack(side=tk.LEFT, padx=5)

        self.solve_bfs_btn = tk.Button(self.control_frame, text="Solve BFS", command=self.solve_bfs)
        self.solve_bfs_btn.pack(side=tk.LEFT, padx=5)

        self.solve_a_star_btn = tk.Button(self.control_frame, text="Solve A*", command=self.solve_a_star)
        self.solve_a_star_btn.pack(side=tk.LEFT, padx=5)

        # Stats display
        self.stats_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.stats_label.pack(pady=10)

    def update_board(self):
        for i in range(3):
            for j in range(3):
                value = self.current_state[i*3 + j]
                self.tiles[i][j].config(text=str(value) if value != 0 else " ")

    def tile_click(self, r, c):
        # For now, tiles are not clickable for manual moves; only for display
        pass

    def randomize_board(self):
        # Generate a solvable random state using BFS shuffle
        self.current_state = list(self.goal_state)
        for _ in range(100):  # Shuffle with 100 random moves
            state = PuzzleState(self.current_state)
            neighbors = state.get_neighbors()
            if neighbors:
                self.current_state = list(random.choice(neighbors).board)
        self.update_board()
        self.stats_label.config(text="")

    def solve_bfs(self):
        self.solve("BFS")

    def solve_a_star(self):
        self.solve("A*")

    def solve(self, algorithm):
        # Disable buttons
        self.randomize_btn.config(state=tk.DISABLED)
        self.solve_bfs_btn.config(state=tk.DISABLED)
        self.solve_a_star_btn.config(state=tk.DISABLED)

        # Run the search
        if algorithm == "BFS":
            result = solve_bfs(self.current_state)
        else:
            result = solve_a_star(self.current_state)

        path_length, nodes_expanded, time_taken, solution_path = result

        if solution_path is None:
            messagebox.showerror("No Solution", "No solution found for this puzzle state.")
            self.enable_buttons()
            return

        # Display stats
        self.stats_label.config(text=f"Algorithm: {algorithm}\nPath Length: {path_length}\nNodes Expanded: {nodes_expanded}\nTime Taken: {time_taken:.6f}s\nMoves: {', '.join(solution_path)}")

        # Animate the solution
        self.animate_solution(solution_path, 0)

    def animate_solution(self, solution_path, step):
        if step < len(solution_path):
            move = solution_path[step]
            self.make_move(move)
            self.update_board()
            self.root.after(400, self.animate_solution, solution_path, step + 1)
        else:
            self.enable_buttons()

    def make_move(self, move):
        zero_index = self.current_state.index(0)
        row, col = divmod(zero_index, 3)
        if move == 'UP' and row > 0:
            swap_index = (row - 1) * 3 + col
        elif move == 'DOWN' and row < 2:
            swap_index = (row + 1) * 3 + col
        elif move == 'LEFT' and col > 0:
            swap_index = row * 3 + (col - 1)
        elif move == 'RIGHT' and col < 2:
            swap_index = row * 3 + (col + 1)
        else:
            return  # Invalid move, but shouldn't happen
        self.current_state[zero_index], self.current_state[swap_index] = self.current_state[swap_index], self.current_state[zero_index]

    def enable_buttons(self):
        self.randomize_btn.config(state=tk.NORMAL)
        self.solve_bfs_btn.config(state=tk.NORMAL)
        self.solve_a_star_btn.config(state=tk.NORMAL)

def main():
    root = tk.Tk()
    gui = PuzzleGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()