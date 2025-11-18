from cell import Cell

class Spreadsheet:
    def __init__(self, rows=10, cols=5):
        self.rows = rows
        self.cols = cols
        self.cells = {(i, j): Cell() for i in range(rows) for j in range(cols)}

    def set_cell_expression(self, row, col, expression):
        print(f"Setting expression '{expression}' at {row}, {col}")
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.cells[(row, col)].set_expression(expression, self)

            cell_name = self._cell_name(row, col)

            self.update_dependents(cell_name)

    def update_dependents(self, cell_name, visited=None):
        if visited is None:
            visited = set()

        if cell_name in visited:
            return
        visited.add(cell_name)

        for (r, c), cell in self.cells.items():
            if cell_name in cell.dependencies:
                print(f"Recalculating dependent cell {self._cell_name(r, c)} because of {cell_name}")
                cell.recalculate(self)
                self.update_dependents(self._cell_name(r, c), visited)

    def _cell_name(self, row, col):
        """Преобразует индексы (0,0) → 'A1'"""
        col_letter = chr(ord('A') + col)
        return f"{col_letter}{row + 1}"

    def resize(self, new_rows, new_cols):
        if new_rows < 0 or new_cols < 0:
            raise ValueError("Rows and columns must be non-negative")

        old_rows = self.rows
        old_cols = self.cols
        self.rows = new_rows
        self.cols = new_cols
        new_cells = {}

        for i in range(min(old_rows, new_rows)):
            for j in range(min(old_cols, new_cols)):
                if (i, j) in self.cells:
                    new_cells[(i, j)] = self.cells[(i, j)]

        for i in range(new_rows):
            for j in range(new_cols):
                if (i, j) not in new_cells:
                    new_cells[(i, j)] = Cell()

        self.cells = new_cells
        print(f"Resized spreadsheet to {new_rows} rows and {new_cols} columns")
