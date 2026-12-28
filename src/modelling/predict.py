"""Within this document, functions related to predicting values are stored"""
from src.data.preprocess_data import set_2_lower_case, clean_special_chars
from src.utils.file_actions import get_from_pickle

import pandas as pd
from typing import List

def predict_dialog_act(utterance: List[str], file_path: str, prep: bool=True) -> str:
    """Returns the predicted dialog act for a given utterance."""
    # Retrieve model
    model = get_from_pickle(file_path=file_path)

    # prep utterance
    X = pd.DataFrame(data={'sentence':utterance})
    if prep:
        X.pipe(func=set_2_lower_case).pipe(func=clean_special_chars, col_name='sentence')

    return model.predict(X.sentence)