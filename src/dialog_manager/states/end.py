"""Within this document the state END and its possible transitions are stored"""

from src.dialog_manager.states.state import State, States

class End(State):
    """The END state extends the basic State. This state, however is the 
    end state of the graph and therefore serves as a decorator to keep track of the
    states since the dialog manager will end when the END state has been reached."""

    def __init__(self, state_name: States) -> None:
        super(End, self).__init__(state_name)

    def determine_next_state(self, utterance: str) -> str:
        return super().determine_next_state(utterance)