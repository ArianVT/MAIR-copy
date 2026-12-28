"""Within this document the state REQUEST_PRICE and its possible transitions are stored"""

from src.dialog_manager.states.state import State, States

class RequestPrice(State):
    """The REQUEST_PRICE state extends the basic State by
    implementing its own logic for determining the next state"""

    def __init__(self, state_name: States) -> None:
        super(RequestPrice, self).__init__(state_name)

    def determine_next_state(self, utterance: str) -> str:
        dialog_act = super().determine_next_state(utterance)

        if dialog_act in ["inform", "request", "reqalts"]: # Due to model incorrect labelling
            if len([0 for keyword2matchtype in self.fsm._keyword_history[-1] if keyword2matchtype.matchtype.name != "DIRECT"]) > 0:
                return States.INFORM_PRICE
            else:
                if all(self.fsm._preferences.values()):
                    return States.REQUEST_MORE
                else:
                    return States.REQUEST_PRICE
        elif dialog_act == "restart":
            if self.fsm._res:
                return States.WELCOME
            else:
                return States.REQUEST_PRICE
        elif dialog_act in ["bye", "thankyou"]:
            return States.END
        else:
            return States.REQUEST_PRICE