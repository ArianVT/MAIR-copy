"""Within this document, functions used to clean and preprocess
data for text classification are stored.
"""

import pandas as pd

def set_2_lower_case(data: pd.DataFrame) -> pd.DataFrame:
    """Set every entry to lowercase."""
    return data.apply(lambda col: col.str.lower())

def clean_special_chars(data: pd.DataFrame) -> pd.DataFrame:
    """Cleans string of characters that are not letters or numbers"""
    # return data[col_name].str.replace(r'[^A-Za-z0-9\s]+', '', regex=True)
    return data.replace(r'[^A-Za-z0-9]', ' ', regex=True).replace(r'\s+', ' ', regex=True)

def clean_double_entries(data: pd.DataFrame, col_name_of_utterances: str) -> pd.DataFrame:
    """In case an utterance appears with different dialog acts,
    only the first dialog act is used as a label."""
    return data.groupby([col_name_of_utterances]).first().reset_index()