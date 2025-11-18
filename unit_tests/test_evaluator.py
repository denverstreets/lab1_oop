import pytest
from spreadsheet import Spreadsheet
from cell import Cell

def test_simple_math():
    sheet = Spreadsheet(3, 3)
    sheet.set_cell_expression(0, 0, "10 + 20")
    assert sheet.get_cell_value(0, 0) == 30

def test_reference():
    sheet = Spreadsheet(3, 3)
    sheet.set_cell_expression(0, 0, "15")
    sheet.set_cell_expression(0, 1, "=A1 + 5")
    assert sheet.get_cell_value(0, 1) == 20

def test_sum_range():
    sheet = Spreadsheet(5, 3)
    sheet.set_cell_expression(0, 0, "10")
    sheet.set_cell_expression(1, 0, "20")
    sheet.set_cell_expression(2, 0, "30")
    sheet.set_cell_expression(3, 0, "=SUM(A1:A3)")
    assert sheet.get_cell_value(3, 0) == 60

def test_circular_reference():
    sheet = Spreadsheet(2, 2)
    sheet.set_cell_expression(0, 0, "=B1")
    sheet.set_cell_expression(0, 1, "=A1")
    assert sheet.get_cell_value(0, 0) == "#CIRCULAR!"