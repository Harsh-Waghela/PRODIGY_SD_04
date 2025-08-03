import tkinter as tk
from tkinter import messagebox

# The main function to solve the Sudoku puzzle using backtracking.
def solve_sudoku(grid):
    """
    Solves a Sudoku puzzle using a backtracking algorithm.

    Args:
        grid (list of list of int): A 9x9 Sudoku grid with 0s representing empty cells.

    Returns:
        bool: True if a solution is found, False otherwise.
    """
    # Find the next empty cell (represented by 0).
    empty_cell = find_empty(grid)

    # If there are no empty cells, the puzzle is solved.
    if not empty_cell:
        return True

    row, col = empty_cell

    # Try numbers from 1 to 9 in the empty cell.
    for num in range(1, 10):
        # Check if the current number is a valid placement.
        if is_valid(grid, row, col, num):
            # If valid, place the number.
            grid[row][col] = num

            # Recursively call the solve function.
            if solve_sudoku(grid):
                return True

            # If the recursive call failed (meaning this path is a dead end),
            # backtrack by resetting the cell to 0.
            grid[row][col] = 0

    # If no number from 1 to 9 works, return False to backtrack.
    return False

# Helper function to find the next empty cell.
def find_empty(grid):
    """
    Finds the next empty cell in the grid.

    Args:
        grid (list of list of int): The Sudoku grid.

    Returns:
        tuple or None: A tuple (row, col) of the empty cell, or None if no empty cell is found.
    """
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return (row, col)
    return None

# Helper function to check if a number is a valid placement.
def is_valid(grid, row, col, num):
    """
    Checks if a number is a valid placement in a given cell.

    Args:
        grid (list of list of int): The Sudoku grid.
        row (int): The row index.
        col (int): The column index.
        num (int): The number to check.

    Returns:
        bool: True if the placement is valid, False otherwise.
    """
    # Check the row.
    for i in range(9):
        if grid[row][i] == num:
            return False

    # Check the column.
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Check the 3x3 subgrid.
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False

    return True

# --- Main program execution with Tkinter GUI ---
class SudokuGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sudoku Solver")

        # Create the grid for the Sudoku board
        self.cells = []
        for i in range(9):
            row_cells = []
            for j in range(9):
                cell_value = tk.StringVar(master)
                # Create a frame for each cell to add a border effect
                frame = tk.Frame(master, borderwidth=1, relief="solid")
                frame.grid(row=i, column=j, padx=1, pady=1)

                # Add a thicker border for the 3x3 subgrids
                if i % 3 == 0 and i != 0:
                    frame.grid(pady=(3, 1))
                if j % 3 == 0 and j != 0:
                    frame.grid(padx=(3, 1))

                # Create the Entry widget
                cell = tk.Entry(
                    frame,
                    textvariable=cell_value,
                    width=3,
                    font=("Arial", 24),
                    justify="center",
                    validate="key",
                    validatecommand=(master.register(self.validate_input), "%S"),
                    bg="#F0F0F0"
                )
                cell.pack(fill="both", expand=True)
                row_cells.append(cell_value)
            self.cells.append(row_cells)

        # Create buttons
        button_frame = tk.Frame(master)
        button_frame.grid(row=9, column=0, columnspan=9, pady=10)

        solve_button = tk.Button(button_frame, text="Solve", command=self.solve_and_display)
        solve_button.pack(side=tk.LEFT, padx=5)

        clear_button = tk.Button(button_frame, text="Clear", command=self.clear_grid)
        clear_button.pack(side=tk.LEFT, padx=5)

    def validate_input(self, text):
        """
        Validates that the input is a single digit from 1 to 9 or an empty string.
        """
        return text.isdigit() and len(text) == 1 or text == ""

    def get_grid_from_gui(self):
        """
        Retrieves the numbers from the GUI and returns them as a 9x9 grid.
        """
        grid = []
        for i in range(9):
            row = []
            for j in range(9):
                value = self.cells[i][j].get()
                row.append(int(value) if value.isdigit() else 0)
            grid.append(row)
        return grid

    def display_grid_on_gui(self, grid):
        """
        Updates the GUI with the values from the solved grid.
        """
        for i in range(9):
            for j in range(9):
                self.cells[i][j].set(str(grid[i][j]))

    def solve_and_display(self):
        """
        Triggers the solving process and updates the GUI.
        """
        grid_to_solve = self.get_grid_from_gui()

        # Check for initial invalid input
        for r in range(9):
            for c in range(9):
                num = grid_to_solve[r][c]
                if num != 0:
                    temp_grid = [row[:] for row in grid_to_solve]
                    temp_grid[r][c] = 0
                    if not is_valid(temp_grid, r, c, num):
                        messagebox.showerror("Error", "Invalid initial puzzle. Please check your numbers.")
                        return

        if solve_sudoku(grid_to_solve):
            self.display_grid_on_gui(grid_to_solve)
            messagebox.showinfo("Success", "Sudoku Solved!")
        else:
            messagebox.showinfo("No Solution", "No solution exists for this puzzle.")

    def clear_grid(self):
        """
        Clears all the cells in the GUI grid.
        """
        for i in range(9):
            for j in range(9):
                self.cells[i][j].set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
