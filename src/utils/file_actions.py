"""Within this document functions related to reating, writing files are stored."""

import pickle
import json

from typing import Any

def save_as_pickle(file_path: str, model: Any) -> None:
    """Saves a model as a pickle file"""
    with open(file_path, "wb") as f:
        pickle.dump(model, f)

def save_results_in_report(file_path: str,
                           model_name: str,
                           model_descr: str,
                           model_best_score: float,
                           model_class_report: str,
                           model_confusion_matrix: str,
                           model_specs: Any="/",
                           append_to_file: bool=False) -> None:
    """Saves the results of a model in a json file"""
    evaluation = {
        "model_name":model_name,
        "model_specs":model_specs,
        "model_descr":model_descr,
        "model_best_score":model_best_score,
        "model_class_report":model_class_report,
        "model_confusion_matrix":model_confusion_matrix
    }
    if append_to_file:
        with open(file_path, "r+") as f:
            data = json.load(f)
            data.append(evaluation)
            f.seek(0)
            json.dump(data, f)
            f.truncate()
    else:
        with open(file_path, "w") as f:
            json.dump([evaluation], f)

def get_from_pickle(file_path: str) -> Any:
    """Returns a model from a pickle file"""
    with open(file_path, 'rb') as f:
        return pickle.load(f)

def get_results_from_report(file_path: str,
                            model_name: str,
                            model_descr: str=None) -> dict:
    """Returns the results of a model from a json file"""
    with open(file_path, 'r') as file:
        data = json.load(file)
    model_info = next(model for model in data if model["model_name"] == model_name) if model_descr is None \
            else next(model for model in data if model["model_name"] == model_name and model["model_descr"] == model_descr)
    return model_info