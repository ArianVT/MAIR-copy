"""Within this file, the enumeration of possible states is stored as well as the basic structure of a state."""

from abc import ABC, abstractmethod
from enum import Enum, unique
from typing import TYPE_CHECKING

from src.modelling.predict import predict_dialog_act
if TYPE_CHECKING:
    from dialog import DialogManager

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

    @abstractmethod
    def determine_next_state(self, utterance: str) -> str:
        """Using the users' utterance, the dialog act and keywords will be extracted
        to determine the next state."""
        dialog_act = predict_dialog_act(utterance=[utterance],
                                            file_path=self.fsm._chosen_model)[0]
        
        keywords = self.fsm._extract_keywords(utterance=utterance)
        keywords2matchtype = self.fsm._update_preferences(keywords=keywords)
        self.fsm._keyword_history.append(keywords2matchtype)
        print(f"speech act: {dialog_act} {keywords if keywords else '()'}")
        return dialog_act