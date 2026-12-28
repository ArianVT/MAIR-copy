"""Within this document the state INFORM_RESTAURANT and its possible transitions are stored"""

from src.dialog_manager.states.state import State, States

class InformRestaurant(State):
    """The INFORM_RESTAURANT state extends the basic State by
    implementing its own logic for determining the next state"""

    def __init__(self, state_name: States) -> None:
        super(InformRestaurant, self).__init__(state_name)

    def determine_next_state(self, utterance: str) -> str:
        dialog_act = super().determine_next_state(utterance)
        
        if dialog_act in ["inform", "reqalts"]:
            if len([0 for keyword2matchtype in self.fsm._keyword_history[-1] if keyword2matchtype.matchtype.name != "DIRECT"]) > 0:
                return States.INFORM_WELCOME
            else:
                if self.fsm._retrieve_restaurants().empty and self.fsm._get_alternative().empty:
                    return States.INFORM_RESTAURANT
                else: 
                    return States.SUGGEST
        elif dialog_act == "restart":
            if self.fsm._res:
                return States.WELCOME
            elif self.fsm._current_state == States.INFORM_RESTAURANT:
                return States.INFORM_RESTAURANT
            else:
                return States.SUGGEST
        elif dialog_act in ["bye", "thankyou"]:
            return States.END
        else:
            return States.WELCOME