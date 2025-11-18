import pytest
from spreadsheet import Spreadsheet

def test_resize():
    sheet = Spreadsheet(2, 2)
    sheet.resize(4, 3)
    assert sheet.rows == 4
    assert sheet.cols == 3
    assert len(sheet.cells) == 12  # 4x3

def test_set_and_get():
    sheet = Spreadsheet(2, 2)
    sheet.set_cell_expression(1, 1, "42")
    assert sheet.cells[(1,1)].expression == "42"
    assert sheet.get_cell_value(1, 1) == 42