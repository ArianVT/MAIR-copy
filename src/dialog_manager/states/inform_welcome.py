"""Within this document the state INFORM_WELCOME and its possible transitions are stored"""

from src.dialog_manager.states.state import State, States

class InformWelcome(State):
    """The INFORM_WELCOME state extends the basic State by
    implementing its own logic for determining the next state"""

    def __init__(self, state_name: States) -> None:
        super(InformWelcome, self).__init__(state_name)
    
    def determine_next_state(self, utterance: str) -> str:
        dialog_act = super().determine_next_state(utterance)

        if dialog_act in ["inform", "reqalts"]:
            if len([0 for keyword2matchtype in self.fsm._keyword_history[-1] if keyword2matchtype.matchtype.name != "DIRECT"]) > 0:
                return States.INFORM_WELCOME
            else:
                if all(self.fsm._preferences.values()):
                    return States.REQUEST_MORE
                else:
                    if not self.fsm._preferences["area"]:
                        return States.REQUEST_AREA
                    elif not self.fsm._preferences["food"]:
                        return States.REQUEST_FOOD
                    else:
                        return States.REQUEST_PRICE
        elif dialog_act == "restart":
            if self.fsm._res:
                return States.WELCOME
            else:
                return States.INFORM_WELCOME
        elif dialog_act in ["ack", "affirm"]:
            self.fsm._update_closest_matches()
            if all(self.fsm._preferences.values()):
                if self.fsm._additional_preference:
                    if self.fsm._retrieve_restaurants().empty and self.fsm._get_alternative().empty:
                        return States.INFORM_RESTAURANT
                    else: 
                        return States.SUGGEST
                else:
                    return States.REQUEST_MORE
            else:
                if not self.fsm._preferences["area"]:
                    return States.REQUEST_AREA
                elif not self.fsm._preferences["food"]:
                    return States.REQUEST_FOOD
                else:
                    return States.REQUEST_PRICE
        else:
            return States.REQUEST_AREA