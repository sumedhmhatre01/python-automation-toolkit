"""Excel and CSV file processing utilities."""

from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile

import pandas as pd

from laptop_automation.core.exceptions import (
    FileOperationError,
    ValidationError,
)


SUPPORTED_FORMATS = {".csv", ".xlsx"}


def validate_file_format(file_path: Path) -> None:
    """Validate supported file formats."""
    if file_path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValidationError(
            "Only CSV and XLSX files are supported."
        )


def read_data(file_path: Path) -> pd.DataFrame:
    """Read data from a CSV or Excel file."""
    validate_file_format(file_path)

    if not file_path.is_file():
        raise FileOperationError(
            f"File not found: {file_path}"
        )

    try:
        if file_path.suffix.lower() == ".csv":
            return pd.read_csv(
                file_path,
                dtype=str,
                keep_default_na=False,
                encoding="utf-8-sig",
            )

        return pd.read_excel(
            file_path,
            engine="openpyxl",
            dtype=str,
            keep_default_na=False,
        )

    except (
        OSError,
        ValueError,
        BadZipFile,
        pd.errors.ParserError,
        pd.errors.EmptyDataError,
    ) as exc:
        raise FileOperationError(
            f"Could not read file: {file_path}"
        ) from exc


def remove_duplicates(
    data: pd.DataFrame,
) -> pd.DataFrame:
    """Remove duplicate rows while keeping the first occurrence."""
    return data.drop_duplicates().reset_index(drop=True)


def merge_files(
    file_paths: list[Path],
) -> pd.DataFrame:
    """Merge files containing matching columns."""
    if not file_paths:
        raise ValidationError(
            "At least one input file is required."
        )

    dataframes = [
        read_data(file_path)
        for file_path in file_paths
    ]

    expected_columns = list(dataframes[0].columns)

    for dataframe in dataframes[1:]:
        if list(dataframe.columns) != expected_columns:
            raise ValidationError(
                "All files must have matching columns "
                "in the same order."
            )

    return pd.concat(
        dataframes,
        ignore_index=True,
    )


def export_data(
    data: pd.DataFrame,
    output_path: Path,
) -> None:
    """Export processed data without overwriting existing files."""
    validate_file_format(output_path)

    if output_path.exists():
        raise FileOperationError(
            f"Output file already exists: {output_path}"
        )

    try:
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        if output_path.suffix.lower() == ".csv":
            content = data.to_csv(
                index=False,
            ).encode("utf-8-sig")

        else:
            buffer = BytesIO()

            with pd.ExcelWriter(
                buffer,
                engine="openpyxl",
            ) as writer:
                data.to_excel(
                    writer,
                    index=False,
                    sheet_name="Data",
                )

                worksheet = writer.sheets["Data"]

                # Keep text beginning with "=" as literal text.
                for row in worksheet.iter_rows():
                    for cell in row:
                        if cell.data_type == "f":
                            cell.data_type = "s"

            content = buffer.getvalue()

        with output_path.open("xb") as file:
            file.write(content)

    except (OSError, ValueError) as exc:
        raise FileOperationError(
            f"Could not export file: {output_path}"
        ) from exc


def process_data(
    input_files: list[Path],
    output_path: Path,
    drop_duplicates: bool = False,
) -> int:
    """Read, merge, optionally clean and export data."""
    validate_file_format(output_path)

    data = merge_files(input_files)

    if drop_duplicates:
        data = remove_duplicates(data)

    export_data(data, output_path)

    return len(data)