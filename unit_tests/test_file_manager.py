import pytest
import os
import json
from file_manager import FileManager
from spreadsheet import Spreadsheet

TEST_FILE = "test_save.json"

@pytest.fixture
def clean_file():
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)
    yield
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

def test_save_load_local(clean_file):
    sheet1 = Spreadsheet(2, 2)
    sheet1.set_cell_expression(0, 0, "100")
    sheet1.set_cell_expression(1, 1, "=A1 + 50")

    assert FileManager.save_local(sheet1, TEST_FILE) == True

    sheet2 = Spreadsheet(1, 1)
    assert FileManager.load_local(TEST_FILE, sheet2) == True

    assert sheet2.rows == 2
    assert sheet2.cols == 2
    assert sheet2.get_cell_value(1, 1) == 150