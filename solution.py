import re

import pandas as pd


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    non_word_chars_pattern = r"[^a-zA-Z_]"

    df = df.copy(deep=True)
    role_no_space = re.sub(r"\s", "", role)
    column_names: list[str] = re.split(non_word_chars_pattern, role_no_space)

    if set(column_names) - set(df.columns.tolist()) or re.findall(
        non_word_chars_pattern, new_column
    ):  # We check whether the column names passed to the function are correct
        return pd.DataFrame([])

    if "+" in role:
        df[new_column] = df[column_names[0]] + df[column_names[1]]
    elif "-" in role:
        df[new_column] = df[column_names[0]] - df[column_names[1]]
    elif "*" in role:
        df[new_column] = df[column_names[0]] * df[column_names[1]]

    return df
