"""Within this file, the enumeration of possible states is stored as well as the basic structure of a state."""

from abc import ABC, abstractmethod
from enum import Enum, unique
from typing import TYPE_CHECKING

import pandas as pd

from src.modelling.predict import predict_dialog_act
from src.data.preprocess_data import set_2_lower_case, clean_special_chars
if TYPE_CHECKING:
    from dialog import DialogManager

from src import app

@unique
class States(Enum):
    """The possible states of the dialog manager"""
    WELCOME = 0
    INFORM_WELCOME = 1
    REQUEST_AREA = 2
    INFORM_AREA = 3
    REQUEST_FOOD = 4
    INFORM_FOOD = 5
    REQUEST_PRICE = 6
    INFORM_PRICE = 7
    REQUEST_MORE = 8
    INFORM_RESTAURANT = 9
    SUGGEST = 10
    INFORM_SUGGEST = 11
    DESCRIBE = 12
    END = 13

class State(ABC):
    """An abstract class for a state that serves as the mold for all other states"""

    def __init__(self, state_name: States) -> None:
        """The constructor for each State setting the name of the state and a connection
        to the dialog manager it belongs to. This allows for a two-way direction of information
        between each state and the dialog manager."""
        self.state_name: States = state_name
        self.fsm: "DialogManager" = None
    
    def _prep_data(self, utterance: str) -> str:
        X = pd.DataFrame(data={'sentence':[utterance]})
        X = X.pipe(func=set_2_lower_case).pipe(func=clean_special_chars)
        return X.sentence.values[0]

    @abstractmethod
    def determine_next_state(self, utterance: str) -> str:
        """Using the users' utterance, the dialog act and keywords will be extracted
        to determine the next state."""
        cleaned_utterance = self._prep_data(utterance=utterance)
        dialog_act = predict_dialog_act(utterance=[cleaned_utterance],
                                        file_path="src/models/lr_bow_21_raw_data.pkl")[0]
        
        keywords = self.fsm._extract_keywords(utterance=cleaned_utterance)
        keywords2matchtype = self.fsm._update_preferences(keywords=keywords)
        self.fsm._keyword_history.append(keywords2matchtype)
        app.logger.info([cleaned_utterance, dialog_act, keywords])
        return dialog_act