"""Within this document the pipeline for the second baseline is constructed and documented."""

from src.data.retrieve_data import retrieve_sentences
from src.modelling.models import Baseline2
from src.modelling.evaluate import generate_confusion_matrix
from src.utils.file_actions import save_as_pickle, save_results_in_report

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

df = retrieve_sentences("data/external/dialog_acts.dat")

## Split data in train and test set
X, y = df["sentence"], df["dialog_act"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.15, random_state=42)

## Modelling
b2 = Baseline2(rules={
    "hello": r"^\bhi|hello|halo\b",
    "inform": r"\bcheap|expensive|east|south|west|north\b",
    "request": r"\bphone|number|address|post|postal|postcode|range|area\b",
    "bye": r"^\bbye|goodbye|good bye\b",
    "thankyou": r"^\bthank you|thanks\b",
    "ack": r"^\bkay|okay|good|fine\b",
    "reqalts": r"\bhow about|another\b",
    "confirm": r"^\bis it|does it\b",
    "reqalts": r"\bis there\b",
    "null": r"\bnoise|inaudible|background_noise|none|nor|um|sil|sill\b",
    "deny": r"\bdont|no|not|wrong\b",
    "restart": r"\bstart over|start again\b"
})
b2.fit(X_train, y_train)
y_pred = b2.predict(X_test)


## Evaluating
save_results_in_report(
    file_path="reports/evals/baseline_2.json",
    model_name="Baseline 2",
    model_specs="/",
    model_descr="Always assigns the majority class: inform",
    model_best_score= accuracy_score(y_test, y_pred),
    model_class_report=classification_report(y_test, y_pred, zero_division=0.0),
    model_confusion_matrix=generate_confusion_matrix(y_test, y_pred).to_string()
)

## Save model (In this particular case not very exiting. Rather it serves as a formality)
save_as_pickle(file_path="models/baselines/baseline_2.pkl", model=b2)
