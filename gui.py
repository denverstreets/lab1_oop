import tkinter as tk
from tkinter import messagebox, filedialog
from spreadsheet import Spreadsheet
from file_manager import FileManager
from datetime import datetime
import os


class SpreadsheetGUI:
    def __init__(self, root, spreadsheet):
        self.root = root
        self.spreadsheet = spreadsheet
        self.mode = 'VALUE'
        self.entries = {}
        self.drive_service = None
        self.setup_gui()

    def setup_gui(self):
        # Header letters
        for c in range(self.spreadsheet.cols):
            label = tk.Label(self.root, text=chr(ord('A') + c), width=10, relief="ridge", bg="#dddddd")
            label.grid(row=0, column=c + 1, sticky="nsew")

        # Rows and cells
        for r in range(self.spreadsheet.rows):
            row_label = tk.Label(self.root, text=str(r + 1), width=4, relief="ridge", bg="#dddddd")
            row_label.grid(row=r + 1, column=0, sticky="nsew")

            for c in range(self.spreadsheet.cols):
                entry = tk.Entry(self.root, width=10)
                entry.grid(row=r + 1, column=c + 1)
                entry.bind('<FocusIn>', lambda e, r=r, c=c: self.select_cell(r, c))
                entry.bind('<Return>', lambda e, r=r, c=c: self.update_cell(r, c, e))
                self.entries[(r, c)] = entry

        button_row = self.spreadsheet.rows + 1

        # Buttons
        tk.Button(self.root, text="Add Row", command=self.add_row).grid(row=button_row, column=0)
        tk.Button(self.root, text="Remove Row", command=self.remove_row).grid(row=button_row, column=1)
        tk.Button(self.root, text="Add Column", command=self.add_column).grid(row=button_row, column=2)
        tk.Button(self.root, text="Remove Column", command=self.remove_column).grid(row=button_row, column=3)
        tk.Button(self.root, text="Save to Local Disk", command=self.save_local).grid(row=button_row, column=4)
        tk.Button(self.root, text="Load from Local", command=self.load_local).grid(row=button_row, column=5)
        tk.Button(self.root, text="Save to Google Drive", command=self.save_to_drive).grid(row=button_row, column=6)
        tk.Button(self.root, text="Load from Drive", command=self.load_from_drive).grid(row=button_row, column=7)
        tk.Button(self.root, text="Toggle Mode", command=self.toggle_mode).grid(row=button_row, column=8)
        tk.Button(self.root, text="Help", command=self.show_help).grid(row=button_row, column=9)

        # Tooltips
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=0)[0], "Add a new row")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=1)[0], "Remove the last row")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=2)[0], "Add a new column")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=3)[0], "Remove the last column")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=4)[0], "Save to local file")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=5)[0], "Load from local file")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=6)[0], "Save to Google Drive")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=7)[0], "Load from Google Drive")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=8)[0], "Toggle value/formula mode")
        self.add_tooltip(self.root.grid_slaves(row=button_row, column=9)[0], "Help / About this program")

        self.update_display()

    def select_cell(self, row, col):
        self.current_cell = (row, col)

    def update_cell(self, row, col, event):
        expr = event.widget.get().strip()
        if not expr:
            return
        self.spreadsheet.set_cell_expression(row, col, expr)
        self.update_display()

    def update_display(self):
        for (r, c), entry in self.entries.items():
            cell = self.spreadsheet.cells.get((r, c))
            entry.delete(0, tk.END)
            if cell:
                if self.mode == 'VALUE':
                    display = str(cell.value) if cell.value is not None else ""
                else:
                    display = cell.expression if cell.expression else ""
                entry.insert(0, display)

    def toggle_mode(self):
        self.mode = 'EXPRESSION' if self.mode == 'VALUE' else 'VALUE'
        self.update_display()

    def add_row(self):
        self.spreadsheet.resize(self.spreadsheet.rows + 1, self.spreadsheet.cols)
        self.refresh_gui()

    def remove_row(self):
        if self.spreadsheet.rows > 1:
            self.spreadsheet.resize(self.spreadsheet.rows - 1, self.spreadsheet.cols)
            self.refresh_gui()

    def add_column(self):
        self.spreadsheet.resize(self.spreadsheet.rows, self.spreadsheet.cols + 1)
        self.refresh_gui()

    def remove_column(self):
        if self.spreadsheet.cols > 1:
            self.spreadsheet.resize(self.spreadsheet.rows, self.spreadsheet.cols - 1)
            self.refresh_gui()

    def refresh_gui(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.entries.clear()
        self.setup_gui()

    def save_local(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON", "*.json"), ("CSV", "*.csv")]
        )
        if filename and FileManager.save_local(self.spreadsheet, filename):
            messagebox.showinfo("Success", f"Saved locally: {os.path.basename(filename)}")

    def load_local(self):
        filename = filedialog.askopenfilename(
            filetypes=[("JSON", "*.json"), ("CSV", "*.csv")]
        )
        if filename and FileManager.load_local(filename, self.spreadsheet):
            self.refresh_gui()
            messagebox.showinfo("Success", f"Loaded: {os.path.basename(filename)}")

    def save_to_drive(self):
        filename = f"spreadsheet_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.json"
        try:
            if FileManager.save_to_drive(self.spreadsheet, filename):
                messagebox.showinfo("Success", f"Saved to Google Drive:\n{filename}")
            else:
                messagebox.showerror("Error", "Failed to save to Google Drive.\nCheck authorization or internet.")
        except Exception as e:
            messagebox.showerror("Error", f"Google Drive error: {str(e)}")

    def load_from_drive(self):
        try:
            if not self.drive_service:
                self.drive_service = FileManager.get_drive_service()

            files = FileManager.list_drive_files(self.drive_service)
            if not files:
                messagebox.showinfo("Info", "No files found on Google Drive.")
                return

            win = tk.Toplevel(self.root)
            win.title("Select File")
            tk.Label(win, text="Choose a file to load:").pack(pady=5)

            listbox = tk.Listbox(win, height=10)
            for _, name in files:
                listbox.insert(tk.END, name)
            listbox.pack(padx=10, pady=5)

            def load_selected():
                sel = listbox.curselection()
                if sel:
                    file_id = files[sel[0]][0]
                    if FileManager.load_from_drive(file_id, self.spreadsheet):
                        self.refresh_gui()
                        messagebox.showinfo("Success", f"Loaded: {files[sel[0]][1]}")
                    win.destroy()

            tk.Button(win, text="Load", command=load_selected).pack(pady=5)
            tk.Button(win, text="Cancel", command=win.destroy).pack()

        except Exception as e:
            messagebox.showerror("Error", f"Load error: {str(e)}")

    def show_help(self):
        help_win = tk.Toplevel(self.root)
        help_win.title("About / Help")
        help_win.geometry("520x420")

        text = (
            "Mini Excel\n\n"
            "This program is a free simplified version of MS Excel.\n"
            "It allows creating tables, entering numbers and formulas,\n"
            "saving spreadsheets locally or to Google Drive.\n\n"

            "Author:\n"
            "  Tkalia Olexandr, student of K-27 group.\n\n"

            "Functionality:\n"
            "  • Enter numbers into cells\n"
            "  • Enter formulas (example: A1 + B2)\n"
            "  • Add/remove rows and columns\n"
            "  • Save spreadsheets as JSON or CSV files\n"
            "  • Load from local disk\n"
            "  • Save to Google Drive\n"
            "  • Load from Google Drive\n"
        )

        label = tk.Label(help_win, text=text, justify="left", anchor="nw")
        label.pack(fill="both", padx=10, pady=10)

    def add_tooltip(self, widget, text):
        def show(e):
            tip = tk.Toplevel(widget)
            tip.wm_overrideredirect(True)
            tk.Label(
                tip, text=text, bg="lightyellow",
                relief="solid", borderwidth=1
            ).pack()
            tip.geometry(f"+{e.x_root + 10}+{e.y_root + 10}")
            widget.tip = tip

        def hide(e):
            if hasattr(widget, 'tip'):
                widget.tip.destroy()

        widget.bind("<Enter>", show)
        widget.bind("<Leave>", hide)
