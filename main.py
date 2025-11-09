import sys
from search import solve_bfs, solve_a_star

# Hard-coded solvable start state (example of a hard puzzle)
START_STATE = [1, 2, 3, 4, 0, 6, 7, 5, 8]  # This is solvable
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def cli_main():
    print("8-Puzzle Solver Comparison")
    print("=" * 40)

    # Run BFS
    print("Running BFS...")
    bfs_result = solve_bfs(START_STATE)
    bfs_path_length, bfs_nodes_expanded, bfs_time_taken, bfs_solution_path = bfs_result

    # Run A*
    print("Running A*...")
    a_star_result = solve_a_star(START_STATE)
    a_star_path_length, a_star_nodes_expanded, a_star_time_taken, a_star_solution_path = a_star_result

    # Display results side by side
    print("\nResults:")
    print("-" * 40)
    print(f"{'Metric':<20} {'BFS':<15} {'A*':<15}")
    print("-" * 40)
    print(f"{'Path Length':<20} {bfs_path_length:<15} {a_star_path_length:<15}")
    print(f"{'Nodes Expanded':<20} {bfs_nodes_expanded:<15} {a_star_nodes_expanded:<15}")
    print(f"{'Time Taken (s)':<20} {bfs_time_taken:<15.6f} {a_star_time_taken:<15.6f}")
    print(f"{'Solution Path':<20} {', '.join(bfs_solution_path) if bfs_solution_path else 'No solution':<15} {', '.join(a_star_solution_path) if a_star_solution_path else 'No solution':<15}")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "gui":
        # Launch GUI
        import gui
        gui.main()  # Assuming gui.py has a main function, but actually it runs directly
    else:
        cli_main()

if __name__ == "__main__":
    main()