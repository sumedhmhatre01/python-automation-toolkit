from pathlib import Path

import pandas as pd
import pytest

from laptop_automation.core.exceptions import (
    FileOperationError,
    ValidationError,
)
from laptop_automation.documents.data_processor import (
    export_data,
    merge_files,
    process_data,
    read_data,
    remove_duplicates,
    validate_file_format,
)


def test_valid_file_format():
    validate_file_format(Path("employees.csv"))
    validate_file_format(Path("employees.xlsx"))


def test_invalid_file_format():
    with pytest.raises(ValidationError):
        validate_file_format(Path("employees.txt"))


def test_missing_file(tmp_path):
    with pytest.raises(FileOperationError):
        read_data(tmp_path / "missing.csv")


def test_read_csv(tmp_path):
    file = tmp_path / "employees.csv"

    file.write_text(
        "ID,Name\n001,John\n002,Alice\n",
        encoding="utf-8",
    )

    data = read_data(file)

    assert len(data) == 2
    assert data.iloc[0]["Name"] == "John"
    assert data.iloc[0]["ID"] == "001"


def test_read_excel(tmp_path):
    file = tmp_path / "employees.xlsx"

    data = pd.DataFrame(
        {
            "ID": ["001", "002"],
            "Name": ["John", "Alice"],
        }
    )

    data.to_excel(file, index=False)

    result = read_data(file)

    assert len(result) == 2
    assert result.iloc[1]["Name"] == "Alice"


def test_remove_duplicates():
    data = pd.DataFrame(
        {
            "ID": [1, 1, 2],
            "Name": ["John", "John", "Alice"],
        }
    )

    result = remove_duplicates(data)

    assert len(result) == 2


def test_merge_files(tmp_path):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"

    first.write_text(
        "ID,Name\n1,John\n",
        encoding="utf-8",
    )

    second.write_text(
        "ID,Name\n2,Alice\n",
        encoding="utf-8",
    )

    result = merge_files([first, second])

    assert len(result) == 2


def test_merge_invalid_columns(tmp_path):
    first = tmp_path / "first.csv"
    second = tmp_path / "second.csv"

    first.write_text(
        "ID,Name\n1,John\n",
        encoding="utf-8",
    )

    second.write_text(
        "ID,Department\n2,IT\n",
        encoding="utf-8",
    )

    with pytest.raises(ValidationError):
        merge_files([first, second])


def test_empty_input_list():
    with pytest.raises(ValidationError):
        merge_files([])


def test_csv_to_excel(tmp_path):
    source = tmp_path / "input.csv"
    output = tmp_path / "output.xlsx"

    source.write_text(
        "ID,Name\n1,John\n",
        encoding="utf-8",
    )

    count = process_data([source], output)

    assert output.exists()
    assert count == 1
    assert read_data(output).iloc[0]["Name"] == "John"


def test_excel_to_csv(tmp_path):
    source = tmp_path / "input.xlsx"
    output = tmp_path / "output.csv"

    data = pd.DataFrame(
        {
            "ID": [1],
            "Name": ["John"],
        }
    )

    data.to_excel(source, index=False)

    count = process_data([source], output)

    assert output.exists()
    assert count == 1
    assert read_data(output).iloc[0]["Name"] == "John"


def test_prevent_overwrite(tmp_path):
    output = tmp_path / "existing.csv"

    output.write_text(
        "Original Content",
        encoding="utf-8",
    )

    data = pd.DataFrame({"ID": [1]})

    with pytest.raises(FileOperationError):
        export_data(data, output)

    assert output.read_text(
        encoding="utf-8"
    ) == "Original Content"


def test_process_with_duplicates(tmp_path):
    source = tmp_path / "input.csv"
    output = tmp_path / "output.csv"

    source.write_text(
        "ID,Name\n1,John\n1,John\n2,Alice\n",
        encoding="utf-8",
    )

    count = process_data(
        [source],
        output,
        drop_duplicates=True,
    )

    assert count == 2
    assert len(read_data(output)) == 2
    assert len(read_data(source)) == 3