import argparse

import openpyxl
import pytest

from DataManager import ControlDataManager
from GUIcontrol import _validResistance
from mux_scan import parse_channels


@pytest.mark.parametrize("text", ["50", "49.9", "1e3"])
def test_valid_resistance_accepts_positive_numbers(text):
    assert _validResistance(text)


@pytest.mark.parametrize("text", ["", "abc", "0", "-5", "nan", "inf"])
def test_valid_resistance_rejects_bad_values(text):
    assert not _validResistance(text)


def test_add_comment_writes_comment_column(tmp_path):
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Shots"
    sheet.append(["SHOT_NUMBER", "DATE", "TIME", "COMMENT", "RESISTANCE"])
    sheet.append(["00001", "01/01/2025", "10:00:00", "old", 50])
    workbook.save(tmp_path / "supRISEshots.xlsx")

    manager = ControlDataManager.__new__(ControlDataManager)
    manager.XL_filepath = str(tmp_path) + "/"
    assert manager.addComment("00001", "new comment")

    row = list(openpyxl.load_workbook(tmp_path / "supRISEshots.xlsx")["Shots"].iter_rows(min_row=2, values_only=True))[0]
    assert row[3] == "new comment"
    assert row[4] == 50


def test_parse_channels_ranges_and_lists():
    assert parse_channels("1-4,8,16") == [1, 2, 3, 4, 8, 16]


def test_parse_channels_rejects_out_of_range():
    with pytest.raises(argparse.ArgumentTypeError):
        parse_channels("0,17")
