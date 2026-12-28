"""Within this document functions related to evaluating the
classification models are stored."""

from src.modelling.predict import predict_dialog_act

import pandas as pd
from typing import List, Tuple

def generate_confusion_matrix(y_test: List[str], 
                              y_pred: List[str]) -> pd.DataFrame:
    """This function creates and returns a confusion matrix"""
    return pd.crosstab(
                pd.Series(y_test, name="actual"), 
                pd.Series(y_pred, name="predicted"), 
                rownames=['actual'],
                colnames=['predicted'],
                normalize="index"
                )

def evaluate_difficult_cases() -> pd.DataFrame: 
    """This function uses both a logistic regression and random
    forest classifier trained on BOW (unigrams or bigrams) to
    test 3 problematic utterances"""
    X = ["i dont want no chicken", "i dont have no money", "no i dont want chicken",
         "repaet please", "cna i have a phone number", "mdoerately priced restaurant"]
    y = ["deny", "deny", "deny", "restart", "request", "inform"]

    y_pred_lr_bow_12 = predict_dialog_act(utterance=X, file_path="models/improved_models/lr_bow_21_raw_data.pkl")
    y_pred_rfc_bow_12 = predict_dialog_act(utterance=X, file_path="models/improved_models/rfc_bow_21_raw_data.pkl")

    return pd.DataFrame(data={
        "instances":["double_negation", "double_negation", "negation", "bad_grammar", "bad_grammar", "bad_grammar"],
        "utterance": X,
        "true_dialog_act": y,
        "predicted_dialog_act_lr": y_pred_lr_bow_12,
        "predicted_dialog_act_rfc": y_pred_rfc_bow_12
    }).set_index("instances")