"""Within this document a collection of user defined models are stored"""

from sklearn.base import BaseEstimator, ClassifierMixin
import numpy as np

class Baseline1(BaseEstimator, ClassifierMixin):
    """Baseline system that, regardless of the content of the
    utterance, always assigns the majority class of in the data.
    (In this particular case this will be the 'inform' label)"""

    def fit(self, X, y=None):
        return self
    
    def predict(self, X):
        return np.array(["inform" for _ in X])
    
class Baseline2(BaseEstimator, ClassifierMixin):
    """A baseline rule-based system based on keyword matching."""

    def __init__(self, *, rules:dict) -> None:
        self.rules = rules

    def fit(self, X, y=None):
        return self
    
    def predict(self, X):
        d_acts = []
        for utter in X:
            for d_act, keywords in self.rules.items():
                if any(keyword in utter for keyword in keywords):
                    d_acts.append(d_act)
                    break
            else:
                d_acts.append("inform")
        return np.array(d_acts)
