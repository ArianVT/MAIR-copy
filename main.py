"""This document serves as the CLI entrance to the project from an outsiders view."""

from src.dialog_manager.dialog import DialogManager
from src.utils.visuals import print_eval_results, print_banner, print_banner_subtitle, print_difficult_cases

import inquirer

def dialog_system():
    """Creates menus for interacting with the user on the dialog system."""
    extra_features = ["Delay the system's responses",
                    "Output the system's responses in all caps",
                    "Allow restarts of the dialog",
                    "Use the keyword baseline model"]
    q1 = [
        inquirer.Checkbox(
            "off_on_feats", message="Which features would you like to turn on? (Press SPACE to select and deselect)",
            choices=extra_features
        )
    ]
    off_on_feats = inquirer.prompt(q1)["off_on_feats"]
    use_delay, use_all_caps, use_res, use_base = False, False, False, False
    if extra_features[0] in off_on_feats: use_delay = True
    if extra_features[1] in off_on_feats: use_all_caps = True
    if extra_features[2] in off_on_feats: use_res = True
    if extra_features[3] in off_on_feats: use_base = True
    dm = DialogManager(delay=use_delay, caps=use_all_caps, res=use_res, base=use_base)
    dm.run()


def view_eval_results():
    """Creates the necessary menus to discern which models' evaluation metrics should be shown"""
    # Check whether the user is interested in looking at the baseline models or improved models with either clean or raw data
    q1 = [
        inquirer.List(
            "kind_of_model", message="What kind of model do you wish to view?",
            choices=["Baseline", "Improved models with raw data", "Improved models with clean data"]
        )
    ]
    kind_of_model=inquirer.prompt(q1)["kind_of_model"]

    # See which model exactly the user would like to evaluate
    q2 = []
    if kind_of_model == "Baseline":
        q2.append(inquirer.List(
            "model_type", message="Which model do you wish to view?",
            choices=["Baseline 1", "Baseline 2"]
        ))
    else:
        q2.append(inquirer.List(
            "model_type", message="Which model do you wish to view?",
            choices=["Logistic Regression", "Random Forest Classifier"]
        ))
    model_type = inquirer.prompt(q2)["model_type"]
    if model_type == "Baseline 1":
        return print_eval_results(path_file="reports/evals/baseline_1.json", model_name=model_type)
    elif model_type == "Baseline 2":
        return print_eval_results(path_file="reports/evals/baseline_2.json", model_name=model_type)
    else:
        # If the user wishes to review the improved models, request which BOW should've been used for the model
        q3 = [inquirer.List(
            "bow_type", message="Which BOW should be used?",
            choices=["BOW (unigrams)", 
                     "BOW (unigrams or bigrams)", 
                     "BOW (bigrams)"]
        )]
        bow_type = inquirer.prompt(q3)["bow_type"]
        file_path = "reports/evals/ml_raw_data.json" if kind_of_model == "Improved models with raw data" else "reports/evals/ml_clean_data.json"
        return print_eval_results(path_file=file_path, model_name=model_type, model_descr=bow_type)

def menu():
    """Starts the CLI with a welcome banner and opening menu."""
    print_banner()
    print_banner_subtitle()
    print("")

    actions = {"See the evaluation results from the models" : view_eval_results, 
               "See the evaluation results from difficult utterances": print_difficult_cases,
               "Use the dialog system": dialog_system}

    q = [
        inquirer.List(
            "type_of_action", message="What do you wish to do?",
            choices=list(actions.keys())
        )
    ]
    
    return actions[inquirer.prompt(q)["type_of_action"]]()

if __name__=="__main__":
    menu()
