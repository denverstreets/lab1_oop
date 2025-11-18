import tkinter as tk
from spreadsheet import Spreadsheet
from gui import SpreadsheetGUI

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Mini Excel")
    spreadsheet = Spreadsheet()
    gui = SpreadsheetGUI(root, spreadsheet)
    root.mainloop()