"""Within this document the pipeline of the first baseline is constructed and documented."""

from src.data.retrieve_data import retrieve_sentences
from src.modelling.models import Baseline1
from src.modelling.evaluate import generate_confusion_matrix
from src.utils.file_actions import save_as_pickle, save_results_in_report

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

df = retrieve_sentences("data/external/dialog_acts.dat")

## Split data in train and test set
X, y = df["sentence"], df["dialog_act"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.15, random_state=42)

## Modelling
b1 = Baseline1()
b1.fit(X_train, y_train)
y_pred = b1.predict(X_test)

## Evaluating
save_results_in_report(
    file_path="reports/evals/baseline_1.json",
    model_name="Baseline 1",
    model_specs="/",
    model_descr="Always assigns the majority class: inform",
    model_best_score= accuracy_score(y_test, y_pred),
    model_class_report=classification_report(y_test, y_pred, zero_division=0.0),
    model_confusion_matrix=generate_confusion_matrix(y_test, y_pred).to_string()
)

## Save model (In this particular case not very exiting. Rather it serves as a formality)
save_as_pickle(file_path="models/baselines/baseline_1.pkl", model=b1)