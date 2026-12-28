"""Within this document the pipeline for the ML models are stored."""

from src.data.preprocess_data import set_2_lower_case, clean_double_entries
from src.data.retrieve_data import retrieve_sentences
from src.modelling.train import cross_validate_models
from src.utils.file_actions import save_as_pickle, save_results_in_report
from src.modelling.evaluate import generate_confusion_matrix

from sklearn.metrics import classification_report
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = retrieve_sentences("data/external/dialog_acts.dat")
df_clean = df.pipe(func=set_2_lower_case).pipe(func=clean_double_entries, col_name_of_utterances='sentence')

# Split 'raw' data into train and test set
X, y = df.sentence, df.dialog_act
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.15, random_state=42)
# Split 'clean' data into train and test set
X_clean, y_clean = df_clean.sentence, df_clean.dialog_act
X_train_clean, X_test_clean, y_train_clean, y_test_clean = train_test_split(X_clean, y_clean, test_size=.15, random_state=42)

# Models that will be trained
params = [
    {   # NOTE: The combination of some penalties with solvers are not possible and will result in warnings or errors.
        #       These will be ignored as these are already expected not to work.
        'clf': [LogisticRegression()],
        'clf__penalty': ['l1', 'l2', 'elasticnet'],
        'clf__random_state':[42],
        'clf__solver':['lblinear', 'newton-cg'],
        'clf__max_iter': list(range(100,400))
    },
    {
        'clf': [RandomForestClassifier()],
        'clf__random_state': [42],
        'clf__n_estimators': list(range(5,50,5)),
        'clf__max_features': ['sqrt', 'log2'],
        'clf__max_depth': list(range(5,10)),
        'clf__criterion': ['gini', 'entropy'],
        'clf__min_samples_leaf': [3]
    }
]

# Transformation models
bow_11 = CountVectorizer(ngram_range=(1,1)) # unigrams
bow_12 = CountVectorizer(ngram_range=(1,2)) # unigrams or bigrams
bow_22 = CountVectorizer(ngram_range=(2,2)) # bigrams

# Raw data
best_classifiers_raw_data_bow_11 = cross_validate_models(X_train=X_train,
                                                        y_train=y_train,
                                                        params=params,
                                                        bow=bow_11)
best_classifiers_raw_data_bow_12 = cross_validate_models(X_train=X_train,
                                                         y_train=y_train,
                                                         params=params,
                                                         bow=bow_12)
best_classifiers_raw_data_bow_22 = cross_validate_models(X_train=X_train,
                                                         y_train=y_train,
                                                         params=params,
                                                         bow=bow_22)

# Clean data
best_classifiers_clean_data_bow_11 = cross_validate_models(X_train=X_train_clean,
                                                           y_train=y_train_clean,
                                                           params=params,
                                                           bow=bow_11)
best_classifiers_clean_data_bow_12 = cross_validate_models(X_train=X_train_clean,
                                                           y_train=y_train_clean,
                                                           params=params,
                                                           bow=bow_12)
best_classifiers_clean_data_bow_22 = cross_validate_models(X_train=X_train_clean,
                                                           y_train=y_train_clean,
                                                           params=params,
                                                           bow=bow_22)

# Save gscv model pipelines
save_as_pickle(file_path="models/improved_models/lr_bow_11_raw_data.pkl", model=best_classifiers_raw_data_bow_11[0])
save_as_pickle(file_path="models/improved_models/lr_bow_21_raw_data.pkl", model=best_classifiers_raw_data_bow_12[0])
save_as_pickle(file_path="models/improved_models/lr_bow_22_raw_data.pkl", model=best_classifiers_raw_data_bow_22[0])
save_as_pickle(file_path="models/improved_models/rfc_bow_11_raw_data.pkl", model=best_classifiers_raw_data_bow_11[1])
save_as_pickle(file_path="models/improved_models/rfc_bow_21_raw_data.pkl", model=best_classifiers_raw_data_bow_12[1])
save_as_pickle(file_path="models/improved_models/rfc_bow_22_raw_data.pkl", model=best_classifiers_raw_data_bow_22[1])

save_as_pickle(file_path="models/improved_models/lr_bow_11.pkl", model=best_classifiers_clean_data_bow_11[0])
save_as_pickle(file_path="models/improved_models/lr_bow_21.pkl", model=best_classifiers_clean_data_bow_12[0])
save_as_pickle(file_path="models/improved_models/lr_bow_22.pkl", model=best_classifiers_clean_data_bow_22[0])
save_as_pickle(file_path="models/improved_models/rfc_bow_11.pkl", model=best_classifiers_clean_data_bow_11[1])
save_as_pickle(file_path="models/improved_models/rfc_bow_21.pkl", model=best_classifiers_clean_data_bow_12[1])
save_as_pickle(file_path="models/improved_models/rfc_bow_22.pkl", model=best_classifiers_clean_data_bow_22[1])

# Save results
model_names = ["Logistic Regression", "Random Forest Classifier"]
model_descrs = ["BOW (unigrams)", "BOW (unigrams or bigrams)", "BOW (bigrams)"]

## --> models with raw data
def generate_scores(grids: list, file_path: str, X_test: list, y_test: list):
    """Saves the results of the best models in a json file"""
    i = 0
    for grid, model_descr in zip(grids, model_descrs):
        for j, model_name in enumerate(model_names):
            y_pred = grid[j].predict(X_test)
            save_results_in_report(file_path=file_path,
                                    model_name=model_name,
                                    model_descr=model_descr,
                                    model_best_score=grid[j].best_score_,
                                    model_specs=grid[j].best_params_,
                                    model_class_report=classification_report(y_test, y_pred, zero_division=0.0),
                                    model_confusion_matrix=generate_confusion_matrix(y_test, y_pred).to_string(),
                                    append_to_file=False if i == 0 else True)
            i+=1
                
generate_scores(grids=[best_classifiers_raw_data_bow_11,
                best_classifiers_raw_data_bow_12,
                best_classifiers_raw_data_bow_22],
                file_path="reports/evals/ml_raw_data.json",
                X_test=X_test, y_test=y_test)
generate_scores(grids=[best_classifiers_clean_data_bow_11,
                best_classifiers_clean_data_bow_12,
                best_classifiers_clean_data_bow_22],
                file_path="reports/evals/ml_clean_data.json",
                X_test=X_test_clean, y_test=y_test_clean)