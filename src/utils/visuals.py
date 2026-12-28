"""Within this document functions and global values related to the CLI output are stored."""

from src.modelling.evaluate import evaluate_difficult_cases
from src.utils.file_actions import get_results_from_report
from src.utils.colors import Font_Effects, Foreground_Color, Background_Color, RGB_Color, CLI_Color, reset_color

import textwrap

# Create CLI colours
first_level_eval_c = CLI_Color(
    foreground_color=Foreground_Color.red,
    font_effect=Font_Effects.bold)
first_level_eval_text1_c = CLI_Color(
    foreground_color=Foreground_Color.white,
    background_color=Background_Color.magenta
)
first_level_eval_text2_c = CLI_Color(
    font_effect=Font_Effects.italic
)
second_level_eval_c = CLI_Color(
    foreground_color=Foreground_Color.yellow,
    font_effect=Font_Effects.bold
)


def print_difficult_cases() -> None:
    """Prints the results from the models with raw data and 
    BOW (unigrams or bigrams) on 3 difficult utterances"""
    # X, y, y_pred_lr, y_pred_rfc = evaluate_difficult_cases()
    d_cases = evaluate_difficult_cases()
    print(first_level_eval_c.color() + "# Evaluation of difficult utterances" + reset_color)
    print("")
    print(d_cases.to_string() + "\n")

def print_banner() -> None:
    """Prints the banner of the CLI application"""
    color = CLI_Color(
        foreground_color=RGB_Color(
            red=234, green=12, blue=100
        )
    )
    banner = "\n ████████╗██╗  ██╗███████╗    ██████╗ ██╗ █████╗ ██╗      ██████╗  ██████╗     ███████╗██╗   ██╗███████╗████████╗███████╗███╗   ███╗ \n"\
             " ╚══██╔══╝██║  ██║██╔════╝    ██╔══██╗██║██╔══██╗██║     ██╔═══██╗██╔════╝     ██╔════╝╚██╗ ██╔╝██╔════╝╚══██╔══╝██╔════╝████╗ ████║\n"\
             "    ██║   ███████║█████╗      ██║  ██║██║███████║██║     ██║   ██║██║  ███╗    ███████╗ ╚████╔╝ ███████╗   ██║   █████╗  ██╔████╔██║\n"\
             "    ██║   ██╔══██║██╔══╝      ██║  ██║██║██╔══██║██║     ██║   ██║██║   ██║    ╚════██║  ╚██╔╝  ╚════██║   ██║   ██╔══╝  ██║╚██╔╝██║\n"\
             "    ██║   ██║  ██║███████╗    ██████╔╝██║██║  ██║███████╗╚██████╔╝╚██████╔╝    ███████║   ██║   ███████║   ██║   ███████╗██║ ╚═╝ ██║\n"\
             "    ╚═╝   ╚═╝  ╚═╝╚══════╝    ╚═════╝ ╚═╝╚═╝  ╚═╝╚══════╝ ╚═════╝  ╚═════╝     ╚══════╝   ╚═╝   ╚══════╝   ╚═╝   ╚══════╝╚═╝     ╚═╝\n\n"
    print(color.color() + banner + reset_color)

def print_banner_subtitle() -> None:
    color = CLI_Color(
        foreground_color=Foreground_Color.bright_cyan
    )
    print(textwrap.fill(text=color.color() + "The dialog system CLI is part of the project for INFOMAIR. "\
                        "An exact description on the project can be found within the README. "\
                        "To navigate the menu, please use the arrow keys. "\
                        "Press ENTER to select options.\n" + reset_color, width=130)) 

def print_eval_results(path_file: str, model_name: str, model_descr: str=None) -> None:
    """Prints the evaluation metrics of the chosen model in a standard format"""
    model_info = get_results_from_report(file_path=path_file,
                                         model_name=model_name,
                                         model_descr=model_descr)
    # Add description to model and generate documentation
    model_descr_ = ""
    if model_descr is None:
        model_descr_ = "This model assigns the majority dialog act: inform, to each input." \
                        if model_name == "Baseline 1" \
                        else "This model uses a rule-based approach to discern to correct dialog act."
    else:
        model_descr_ = f"This {model_name} model uses {model_descr}" \
                        f". After cross-validation it was found that the following parameters score best: {model_info['model_specs']}" 
    
    # Create form
    return_val = first_level_eval_c.color() + f"# Model evaluation: {model_name}\n\n" + reset_color \
               + first_level_eval_text1_c.color() + model_descr_ + reset_color \
               + first_level_eval_text2_c.color() + f"\n\nThis model's best score is: {model_info['model_best_score']}" + reset_color \
               + second_level_eval_c.color() + "\n\n## Classification Report" + reset_color \
               + "\n\n" + model_info["model_class_report"] \
               + second_level_eval_c.color() + "\n\n## Confusion Matrix" + reset_color \
               + "\n\n" + model_info["model_confusion_matrix"]
    print(return_val)