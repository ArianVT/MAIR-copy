from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline

from typing import Any
import copy

def cross_validate_models(X_train: list,
                          y_train: list,
                          params: list,
                          bow: Any,
                          cv:int=3) -> list:
    estimators = []
    params_ = copy.deepcopy(params)
    for param in params_:
        classifier = param['clf'][0]
        param.pop('clf')

        # Build pipeline
        pipeline = [('bow', bow), ('clf', classifier)]

        # Perform cross validation
        gscv = GridSearchCV(Pipeline(pipeline), param_grid=param, cv=cv)
        gscv.fit(X_train, y_train)

        # Save best classifier
        estimators.append(gscv)
    return estimators